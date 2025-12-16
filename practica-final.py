   #Paso 1: Definir el valor actual de las monedas (euro y dolar con respecto al peso Mexicano)

tipo_cambio_eur_a_mxn = 23.70
tipo_cambio_usd_a_mxn = 20.75

# Paso 2: Solicitar al usuario el tipo de conversión (eur a mex o usd a mex)
tipo_conversion = input("ingrese la moneda de origen para la conversión: ")

# Paso 3: Solicitar al usuario el monto a convertir

monto_a_convertir = float(input("ingrese el monto a convertir: "))

# Paso 4: Realizar la converión utilizando el tipo de cambio correspondiente
# Paso 5: Mostrar el resultado de la conversión al usuario

if tipo_conversion.upper() == "EUR":
    resultado = monto_a_convertir * tipo_cambio_eur_a_mxn
    print("El resultado de la conversión de EUR a MXN es:", resultado)
elif tipo_conversion.upper() == "USD":
    resultado = monto_a_convertir * tipo_cambio_usd_a_mxn
    print("El resultado de la conversión de USD a MXN es:", resultado)
else:
    print("No está disponible este tipo de conversión actualmente")

