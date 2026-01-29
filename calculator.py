
def add(num1,num2):
    return num1+num2
def substract(num1,num2):
    return num1-num2
def multiply(num1,num2):
    return num1*num2
def divide(num1,num2):
    return num1//num2

print ("select one operation in:\n 1.addition\n 2.substraction\n 3.multiplication\n 4.division")

sel =int(input("select one option: "))
num1 = int(input("enter num1:"))
num2 = int(input("enter num2:"))

if sel==1:
    print(num1, "+", num2, "=", add(num1,num2))
elif sel==2:
    print(num1, "-", num2, "=", substract(num1,num2))
elif sel==3:
    print(num1, "*", num2, "=", multiply(num1,num2))
elif sel==4:
    print(num1, "//", num2, "=", divide(num1,num2))
else:
    print("invalid option")

print("thank you !!")


