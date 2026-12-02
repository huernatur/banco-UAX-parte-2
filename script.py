from classes import Cliente, CuentaBancaria, CuentaAhorro, CuentaCorriente
from math import isfinite
import json
from pathlib import Path

ARCHIVO = Path(__file__).with_name("clientes.json.txt")


def pedir_cantidad(mensaje):
    try:
        cantidad = float(input(mensaje).replace(',', '.'))
        if isfinite(cantidad) and cantidad >= 0:
            return cantidad
    except ValueError:
        pass
    print('Cantidad no válida.')
    return None


def buscar_cuenta(cuentas):
    numero = input('Número de cuenta: ').strip()
    for cuenta in cuentas:
        if cuenta.numero_cuenta == numero:
            return cuenta
    print('Cuenta no encontrada.')
    return None


def comprobar_pin(cliente):
    if not cliente.pin or input('PIN: ') == cliente.pin:
        return True
    print('PIN incorrecto.')
    return False


# Guardar los clientes y sus cuentas en un archivo de texto JSON.
def guardar_datos(clientes):
    datos = []
    for cliente in clientes:
        registro = {"nombre": cliente.nombre, "apellido": cliente.apellido,
                    "pin": cliente.pin, "cuentas": []}
        for cuenta in cliente.cuentas:
            datos_cuenta = {"numero_cuenta": cuenta.numero_cuenta,
                            "saldo": cuenta.saldo, "moneda": cuenta.moneda}
            if isinstance(cuenta, CuentaAhorro):
                datos_cuenta["tipo"] = "ahorro"
                datos_cuenta["tipo_interes"] = cuenta.tipo_interes
            elif isinstance(cuenta, CuentaCorriente):
                datos_cuenta["tipo"] = "corriente"
                datos_cuenta["limite_descubierto"] = cuenta.limite_descubierto
            else:
                datos_cuenta["tipo"] = "basica"
            registro["cuentas"].append(datos_cuenta)
        datos.append(registro)
    with open(ARCHIVO, "w", encoding="utf-8") as archivo:
        json.dump(datos, archivo, indent=4, ensure_ascii=False)


# Recuperar los objetos guardados al iniciar el programa.
def cargar_datos():
    clientes = []
    cuentas = []
    try:
        with open(ARCHIVO, "r", encoding="utf-8") as archivo:
            datos = json.load(archivo)
    except FileNotFoundError:
        return clientes, cuentas
    for registro in datos:
        cliente = Cliente(registro["nombre"], registro["apellido"], registro["pin"])
        clientes.append(cliente)
        for dato in registro["cuentas"]:
            numero = dato["numero_cuenta"]
            moneda = dato["moneda"]
            if dato["tipo"] == "ahorro":
                cuenta = CuentaAhorro(numero, cliente, dato["tipo_interes"], moneda)
            elif dato["tipo"] == "corriente":
                cuenta = CuentaCorriente(numero, cliente, dato["limite_descubierto"], moneda)
            else:
                cuenta = CuentaBancaria(numero, cliente, moneda)
            cuenta.saldo = dato["saldo"]
            cuentas.append(cuenta)
    return clientes, cuentas


def main():
    try:
        clientes, cuentas = cargar_datos()
    except (ValueError, KeyError, TypeError, OSError):
        print("No se pueden leer los datos. Revise el archivo antes de continuar.")
        return
    activo = True
    while activo:
        print('\n===== BANCO DE LA UAX =====')
        print('1. Crear cliente')
        print('2. Crear cuenta bancaria')
        print('3. Ingresar dinero')
        print('4. Retirar dinero')
        print('5. Consultar saldo')
        print('6. Calcular intereses')
        print('7. Mostrar todas las cuentas')
        print('8. Salir')
        opcion = input('Seleccione una opción: ')

        if opcion == '1':
            nombre = input('Nombre: ').strip()
            apellido = input('Apellido: ').strip()
            pin = input('PIN opcional: ').strip()
            if not nombre or not apellido:
                print('Introduzca nombre y apellido.')
                continue
            cliente = Cliente(nombre, apellido, pin)
            clientes.append(cliente)
            guardar_datos(clientes)
            print('Cliente creado:', cliente)

        elif opcion == '2':
            if not clientes:
                print('Primero debe crear un cliente.')
                continue
            for i in range(len(clientes)):
                print(i + 1, clientes[i])
            try:
                posicion = int(input('Seleccione un cliente: ')) - 1
            except ValueError:
                print('Selección incorrecta.')
                continue
            if not 0 <= posicion < len(clientes):
                print('Selección incorrecta.')
                continue
            cliente = clientes[posicion]
            if not comprobar_pin(cliente):
                continue
            numero = input('Número de la nueva cuenta: ').strip()
            repetida = False
            for cuenta in cuentas:
                if cuenta.numero_cuenta == numero:
                    repetida = True
            if repetida or not numero:
                print('Número de cuenta incorrecto o repetido.')
                continue
            print('1. Básica\n2. Ahorro\n3. Corriente')
            tipo = input('Tipo de cuenta: ')
            if tipo == '1':
                cuenta = CuentaBancaria(numero, cliente)
            elif tipo == '2':
                interes = pedir_cantidad('Interés anual (%): ')
                if interes is None:
                    continue
                cuenta = CuentaAhorro(numero, cliente, interes)
            elif tipo == '3':
                limite = pedir_cantidad('Límite de descubierto: ')
                if limite is None:
                    continue
                cuenta = CuentaCorriente(numero, cliente, limite)
            else:
                print('Tipo de cuenta incorrecto.')
                continue
            cuentas.append(cuenta)
            guardar_datos(clientes)
            print('Cuenta creada correctamente.')

        elif opcion in ('3', '4', '5', '6'):
            cuenta = buscar_cuenta(cuentas)
            if cuenta is None or not comprobar_pin(cuenta.cliente):
                continue
            if opcion == '3' or opcion == '4':
                cantidad = pedir_cantidad('Cantidad en euros: ')
                if cantidad is None:
                    continue
                cantidad = round(cantidad, 2)
                if opcion == '3':
                    correcto = cuenta.ingresar(cantidad)
                else:
                    correcto = cuenta.retirar(cantidad)
                if correcto:
                    guardar_datos(clientes)
                    print('Operación realizada. Saldo:', cuenta.obtener_saldo())
                else:
                    print('Cantidad no válida o saldo insuficiente.')
            elif opcion == '5':
                print('Saldo:', cuenta.obtener_saldo())
            elif isinstance(cuenta, CuentaAhorro):
                meses = pedir_cantidad('Número de meses: ')
                if meses is not None:
                    intereses = cuenta.calcular_intereses(meses)
                    print(f'Intereses estimados: {intereses:.2f} EUR')
                    print(f'Saldo estimado: {cuenta.saldo + intereses:.2f} EUR')
            else:
                print('Esta opción es solo para cuentas de ahorro.')
        elif opcion == '7':
            if not cuentas:
                print('No hay cuentas registradas.')
            for cuenta in cuentas:
                print(cuenta.numero_cuenta, type(cuenta).__name__)
        elif opcion == '8':
            activo = False
            print('Gracias por utilizar el Banco de la UAX.')
        else:
            print('Opción incorrecta.')


if __name__ == '__main__':
    main()
