

print("Conversor de moneda")

monto_a_conv = float(input("Ingresar pesos mexicanos a convertir: "))

print("Seleccionar opción de moneda (Ingresar sólo número de opcion)")
print("1. USD")
print("2. Euro")

divisa = int(input("Opcion Elegida: "))

if divisa == 1:
    cotizacion_USD = float(input("Ingresá cotización actual de USD: "))
else:
    cotizacion_euro = float(input("Ingresá cotización actual de EURO: "))

if divisa == 1:
    monto_convertido = monto_a_conv / cotizacion_USD
else:
    monto_convertido = monto_a_conv / cotizacion_euro

print("El monto total final es", monto_convertido)