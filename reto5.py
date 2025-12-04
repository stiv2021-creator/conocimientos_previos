def calcular_nomina(valor_hora, horas_trabajadas, fondo_empleados, otras_deducciones, activo):
    if activo:
        salario_bruto = valor_hora * horas_trabajadas
        total_deducciones = fondo_empleados + otras_deducciones
        total_pagar = salario_bruto - total_deducciones
        return total_pagar
    else:
        return 0  


valor_hora = float(input("Ingrese el valor por hora: "))
horas_trabajadas = float(input("Ingrese la cantidad de horas trabajadas: "))
fondo_empleados = float(input("Ingrese el valor de deducción del fondo de empleados: "))
otras_deducciones = float(input("Ingrese otras deducciones: "))


activo_input = input("¿El empleado está activo? (si/no): ").lower()
activo = activo_input in ["si", "sí"]


total_nomina = calcular_nomina(valor_hora, horas_trabajadas, fondo_empleados, otras_deducciones, activo)


if activo:
    print(f"El total a pagar al empleado es: ${total_nomina:.2f}")
else:
    print("El empleado no está activo, no hay pago de nómina.")
