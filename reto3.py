precio_unitario = float(input("ingresa el valor por unidad: "))
cantidad = int(input("ingresa la cantidad: "))

def total_venta (precio_unitario,cantidad):
    total = precio_unitario * cantidad
    return total

total = total_venta (precio_unitario,cantidad)
print(f"el valor total es de: ${total:.2f}")