print("=== Mini Calculadora ===")
print("Operaciones: +  -  *  /  **  //  %")

num1 = int(input("Ingresa el primer número: "))
op = input("Ingresa el operador: ")
num2 = int(input("Ingresa el segundo número: "))

if op == "+":
    print("Resultado:", num1 + num2)
elif op == "-":
    print("Resultado:", num1 - num2)
elif op == "*":
    print("Resultado:", num1 * num2)
elif op == "/":
    print("Resultado:", num1 / num2)
elif op == "**":
    print("Resultado:", num1 ** num2)
elif op == "//":
    print("Resultado:", num1 // num2)
elif op == "%":
    print("Resultado:", num1 % num2)
else:
    print("Operador no válido")
