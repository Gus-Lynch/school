while True:
    try:
        a = int(input("a: "))
        break
    except ValueError:
        print("Enter a valid number")

while True:
    try:
        b = int(input("b: "))
        break
    except ValueError:
        print("Invalid input")

ope = ["+", "-","*", "/", "%"]   

while True:     
    op = input("enter operation: ")
    if op in ope:
        break
    else:
        print("Invalid operation, please enter only + _ / % *")

if op == "+":
    answer = a + b
    print(f"{a} + {b} = {answer}")
elif op == "-":
    answer = a - b
    print(answer)
elif op == "/":
    answer = a / b
    print(answer)
elif op == "*":
    answer = a * b
    print(answer)
elif op == "%":
    answer = a % b
    print(answer)
else:
    print("Enter a valid operation")