#Paso 1 :Definir el valor actual del Euro y Dolar con respecto al Peso Mexicano

tipo_cambio_eur_a_mxn = 23.70 #En un caso realista se consume informacion actualizada de una BDD o API
tipo_cambio_usd_a_mxn = 20.70

#Paso 2: Solicitar al usuario el tipo de conversion (Euro a MXN o Dolar a MXN)

tipo_conversion = input("Ingrese la moneda de origen para la conversion (EUR/USD): ")

#Paso 3: Solicitar al usuario el monto a convertir.

monto_a_convertir = float(input("Ingrese el monto a convertir: "))

#Paso 4: Relizar la conversion utilizando el tipo de cambio correspondiente
#Paso 5: Mostrar el resultado de la conversion al usuario

if tipo_conversion.upper() == "EUR":
    resultado = monto_a_convertir * tipo_cambio_eur_a_mxn
    print("El resultado de la conversion de EUR a MXN es:", resultado)
elif tipo_conversion.upper() == "USD":
    resultado = monto_a_convertir* tipo_cambio_usd_a_mxn
    print("El resultado de la conversion de USD a MXN es:", resultado)
else:
    print("No esta disponible este tipo de conversion actualmente")