dia_1 = float(input("cuanto te gastaste el lunes: "))
dia_2 = float(input("cuanto te gastaste el martes: "))
dia_3 = float(input("cuanto te gastaste el miercoles: "))
dia_4 = float(input("cuanto te gastaste el jueves: "))
dia_5 = float(input("cuanto te gastaste el viernes: "))
dia_6 = float(input("cuanto te gastaste el sabado: "))

def gastos_semana (dia_1,dia_2,dia_3,dia_4,dia_5,dia_6):
    total = dia_1 + dia_2 + dia_3 + dia_4 + dia_5 + dia_6
    return total
total = gastos_semana (dia_1,dia_2,dia_3,dia_4,dia_5,dia_6)
print (f"el gasto total de la semana es de: ${total:.2f}")