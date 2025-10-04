
print("Conversor de moneda")

seguir = "s" #Esta variable controla el bucle. 

while seguir.lower() == "s": # acá inicia el bucle. Es decir, mientras la variable seguir continúe en valor "s" el bucle va a continuar

    monto_a_conv = float(input("Ingresar monto a convertir: "))

    print("Seleccionar moneda origen (Ingresar sólo número de opcion)")
    print("1. USD")
    print("2. Euro")

    divisa = int(input("Opcion Elegida: "))

    if divisa == 1:
        cotizacion_USD = float(input("Ingresá cotización actual de USD: "))
    elif divisa == 2:
        cotizacion_euro = float(input("Ingresá cotización actual de EURO: "))
    else: 
        print("la opcion elegida no está disponible")
        seguir = input("\n¿Querés hacer otra conversión? (s/n): ")
        continue #el comando salta el restante del código y vuelve al inicio del while previamente valida el valor de la variable seguir


    if divisa == 1:
        monto_convertido = monto_a_conv * cotizacion_USD
    else:
        monto_convertido = monto_a_conv * cotizacion_euro

    print("El monto total final es", monto_convertido)

    seguir = input("\n¿Querés hacer otra conversión? (s/n): ") #"Este input podría convertir a la variable que controla el bucle en n. Si sigue como s, el bucle vuelve."

print("Gracias por usar el conversor")