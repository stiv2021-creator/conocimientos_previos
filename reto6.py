precio_original  = float(input("ingrese el precio original: "))
porcentaje_descuento = float(input("ingrese el descuento: "))

def valor_final(precio_original, porcentaje_descuento):
    porcentaje_descuento = precio_original * (porcentaje_descuento/100)
    precio_final = precio_original - porcentaje_descuento
    return precio_final


precio_final = valor_final(precio_original, porcentaje_descuento)
print(f"el precio final con descuento es: ${precio_final:.2f}")