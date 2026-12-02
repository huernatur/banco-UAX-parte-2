# Banco de la UAX — Parte 2

Este proyecto es una práctica de Python para trabajar conceptos básicos de programación y programación orientada a objetos, con un nivel de primer curso del Grado en Ciencias Físicas.

El programa simula algunas operaciones de un banco desde la terminal. Permite crear clientes, abrir cuentas, ingresar y retirar dinero y consultar el saldo. También guarda los datos para poder recuperarlos al volver a abrirlo.

## Archivos del proyecto

| Archivo | Para qué sirve |
| --- | --- |
| `script.py` | Muestra el menú, recoge las respuestas y carga y guarda los datos. |
| `classes.py` | Define los clientes y los tres tipos de cuenta. |
| `clientes.json.txt` | Guarda los clientes y sus cuentas en formato JSON. |
| `README.md` | Explica cómo utilizar el programa. |
| `.gitignore` | Indica qué archivos debe ignorar Git. |
| `.gitattributes` | Configura el tratamiento de los archivos de texto en Git. |

## Qué hace falta

Hace falta tener Python 3 instalado. No hay que instalar librerías externas: `json`, `pathlib` y `math` forman parte de Python. Se puede usar Visual Studio Code u otro editor, aunque también basta con una terminal.

## Cómo ejecutarlo

1. Descomprime `Banco_UAX_JSON version 2.zip` en una carpeta.
2. Abre una terminal en la carpeta que contiene `script.py` y `classes.py`.
3. Ejecuta:

   ```bash
   python script.py
   ```

   En Windows también puedes probar:

   ```bash
   py script.py
   ```

   En sistemas donde Python 3 se ejecuta con `python3`, utiliza:

   ```bash
   python3 script.py
   ```

El ZIP ya incluye los nombres que necesita el programa. Si utilizas los archivos adjuntos por separado, cambia `script(9).py` por `script.py`, `classes(9).py` por `classes.py` y `clientes.json(1).txt` por `clientes.json.txt`. Colócalos en la misma carpeta. El nombre del archivo de datos debe ser exactamente `clientes.json.txt`, aunque su contenido sea JSON.

## Cómo usar el menú

| Opción | Qué permite hacer |
| --- | --- |
| 1. Crear cliente | Introducir nombre, apellido y un PIN opcional. |
| 2. Crear cuenta bancaria | Elegir un cliente y abrir una cuenta básica, de ahorro o corriente. |
| 3. Ingresar dinero | Añadir una cantidad al saldo de una cuenta. |
| 4. Retirar dinero | Sacar dinero, respetando el saldo o el descubierto permitido. |
| 5. Consultar saldo | Mostrar el saldo de la cuenta elegida. |
| 6. Calcular intereses | Estimar los intereses de una cuenta de ahorro durante un número de meses. |
| 7. Mostrar todas las cuentas | Mostrar los números de cuenta y sus tipos. |
| 8. Salir | Cerrar el programa. |

Primero hay que crear un cliente y después una cuenta a su nombre. Cada número de cuenta debe ser distinto y no puede estar vacío. Para operar con una cuenta se pide su número y, si el cliente tiene PIN, también su PIN. El PIN se comprueba igualmente al abrir una cuenta para ese cliente.

Las cantidades admiten coma o punto decimal, por ejemplo `25,50` o `25.50`. Los ingresos y las retiradas deben ser mayores que cero y se redondean a dos decimales. El interés anual, los meses y el límite de descubierto admiten cero, pero no valores negativos.

## Tipos de cuenta

- **Cuenta básica (`CuentaBancaria`):** permite ingresar y retirar dinero, pero no dejar el saldo en negativo.
- **Cuenta de ahorro (`CuentaAhorro`):** tiene las operaciones de la cuenta básica y permite calcular intereses simples con un porcentaje anual.
- **Cuenta corriente (`CuentaCorriente`):** permite retirar dinero aunque el saldo quede en negativo, hasta el límite de descubierto elegido. Por ejemplo, con saldo cero y un límite de 100 euros se pueden retirar hasta 100 euros.

Las cuentas creadas desde el menú utilizan euros (`EUR`) y empiezan con saldo cero.

## Ejemplo con una cuenta de ahorro

Para probar el programa desde los datos vacíos del ZIP:

1. Crea un cliente con la opción 1. Puedes dejar el PIN vacío pulsando Intro.
2. Elige la opción 2, selecciona ese cliente y escribe `1001` como número de cuenta.
3. Escoge el tipo 2, cuenta de ahorro, e introduce `4` como interés anual.
4. Con la opción 3, ingresa `1000` en la cuenta `1001`.
5. Elige la opción 6 para esa cuenta e introduce `6` meses.

El cálculo que utiliza el programa es:

```text
intereses = saldo × (interés anual / 100) × (meses / 12)
```

En este ejemplo, los intereses estimados son `20.00 EUR` y el saldo estimado es `1020.00 EUR`. La opción 6 solo muestra una estimación: no ingresa los intereses ni cambia el saldo guardado, que sigue siendo `1000.00 EUR`.

## Guardado de datos

Al iniciar el programa se lee `clientes.json.txt`, situado junto a `script.py`. Los datos se guardan automáticamente al crear un cliente o una cuenta y después de cada ingreso o retirada realizada correctamente. No hace falta esperar a salir para que se guarden esos cambios.

El archivo conserva nombres, apellidos, PIN, números de cuenta, saldos y monedas. También guarda el porcentaje de interés o el límite de descubierto cuando corresponde.

En el ZIP, este archivo contiene `[]`, que representa una lista vacía. El archivo de datos adjunto por separado ya contiene registros de ejemplo. Si no existe el archivo de datos, el programa comienza sin clientes y lo crea cuando guarda un cambio. Un archivo vacío de texto no equivale a `[]`: no es un JSON válido.

Si aparece el mensaje «No se pueden leer los datos. Revise el archivo antes de continuar», comprueba el contenido y el formato de `clientes.json.txt`. Antes de modificarlo a mano, conviene hacer una copia para conservar los datos.

## Qué se practica

El proyecto utiliza variables, listas, condicionales, bucles, funciones y manejo de algunas excepciones. También permite ver cómo se relacionan los objetos: cada cliente tiene una lista de cuentas, y cada cuenta está asociada a un cliente.

Las clases `CuentaAhorro` y `CuentaCorriente` heredan de `CuentaBancaria`. Así reutilizan parte de su código. La cuenta de ahorro añade el cálculo de intereses y la corriente adapta la retirada para permitir el descubierto.

## Límites de la práctica

Es una simulación educativa. El PIN es opcional, se guarda como texto sin cifrar y no se pide para listar los números y tipos de cuenta con la opción 7. Por eso deben utilizarse datos ficticios. El programa tampoco incluye transferencias, borrado de cuentas ni un historial de movimientos.
