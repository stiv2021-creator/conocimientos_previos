def saldo_final (a,b,c,d):
    return a + b - (c + d)
a = int(input("ingrese el valor de a: "))
b = int(input("ingrese el valor de b: "))
c = int(input("ingrese el valor de c: "))
d = int(input("ingrese el valor de d: "))
print(f"el saldo final es : {saldo_final(a,b,c,d)}")
