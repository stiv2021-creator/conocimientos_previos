saldo_inicial_mes = float(input("ingrese el saldo inicial del mes: "))
cantidad_comprada = float(input("ingrese la cantidad comprada del mes: "))
cantidad_vendida = float(input("ingrese la cantidad vendida del mes: "))
Catidad_baja = float(input("ingrese la cantidad dada de baja en el mes: "))





def saldo_final(saldo_inicial_mes,cantidad_comprada,cantidad_vendida,Catidad_baja):
    total = saldo_inicial_mes + cantidad_comprada - (cantidad_vendida + Catidad_baja)
    return total
total = saldo_final(saldo_inicial_mes,cantidad_comprada,cantidad_vendida,Catidad_baja)
print(f"saldo final del inventario: {total}")