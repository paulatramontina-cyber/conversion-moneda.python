
    #Paso 1:Definir el Valor actual del Euro y dolar con respecto al peso Mexicano
    
tipo_cambio_eur_mxn= 23.70 #en algo mas prolijo deberia consumirse la informacion de una API, pero por ahora lo dejo hardcodeado 
tipo_cambio_usd_mxn= 1340.50

     #Paso 2: Solicitar al usuario el tipo de conversion (euro a Mex o Dólar a Mex) 
     
tipo_conversion = input("Ingrese la moneda origen para la conversion (EUR/USD): ") 

     #Paso 3: Solicitar al usuario el monto a convertir 
     
monto_a_convertir = float(input("Ingrese el monto a convertir: ")) #sto sería un casteo para convertir un string en un numero float

     #Paso 4: Realizar la conversion utilizando el tipo de cambio correspondiente     
     #Paso 5: Mostrar el resultado de la conversion al usuario 
     
if tipo_conversion.upper() == "EUR":
    resultado = monto_a_convertir * tipo_cambio_eur_mxn 
    print("El resultado de la conversion de EUR a MXN es: ", resultado) 
elif tipo_conversion.upper() == "USD":
    resultado = monto_a_convertir * tipo_cambio_usd_mxn
    print("El resultado de la conversion de USD a MXN es: ", resultado) 
else:
    print("Tipo de conversion no valido")   
    
