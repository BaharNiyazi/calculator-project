def plus(x,y):
    return x+y
def negetive(x,y):
    return x-y
def multiplication(x,y):
    return x*y
def devision(x,y):
    if y==0:
        return("rror: division by zero")
    return x/y

z = float(input("Enter your first number: "))
a=input("What operation? (+, -, *, /): ")
b = float(input("Enter your second number: "))

if a == "+":
    result = plus(z, b)
elif a == "-":
    result = negetive(z, b)
elif a == "*":
    result = multiplication(z, b)
elif a == "/":
    result = devision(z, b)
else:
    result = "Invalid operation!"

print(f"{z} {a} {b} = {result}")       