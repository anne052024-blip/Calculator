def addition(a,b):
    return a+b
def subtraction(a,b):
    return a-b
def multiply(a,b):
    return a*b
def divide(a,b):
    if b == 0:
        return "can't divide by zero"
    return a/b

while True:
    print("\n====Calculator====")
    print("1.Addition")
    print("2.Subtraction")
    print("3.Multiply")
    print("4.Divide")
    print("5.Exit")

    choice = input("Enter Your Choice:")

    if choice == "5":
        print("Calculator Closed!")
        break

    num1= float (input("Enter first number"))
    num2= float (input("Enter second number"))
    
    if choice == "1":
        print("Result:",addition (num1,num2))
    
    elif choice == "2":
        print("Result:",subtraction (num1,num2))
    
    elif choice == "3":
        print("Result:",multiply (num1,num2))
    
    elif choice == "4":
        print("Result:",divide (num1,num2))
    
    else:
        print("Invalid Choice!")
        
