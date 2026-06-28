def add(a,b):
    return a+b
def subtract(a,b):
    return a-b
def Multiplication(a,b):
    return a*b
def Divide(a,b):
        return a%b
while True :
    print("#-------------------Calculator---------------#")
    print("1. ADDITION(+)")
    print("2. SuBTRACTION(-)")
    print("3. MULTIPLICATION(*)")
    print("4. DIVIDE(%)")
    print("5. EXIT")
    choice = int(input("Enter the choice (1-5): "))
    if choice ==5:
     print("thank you")
     break
    if choice in (1,2,3,4):
     n1 = float(input("Enter the number 1:"))
     n2 = float(input("Enter the number 2 :"))
     if choice== 1:
           print("Result",add(n1,n2))
     elif  choice==2:
           print("Result", subtract(n1,n2))
     elif choice ==3:
           print("Result",Multiplication(n1,n2))
    elif choice== 4:
           print("Result" ,Divide(n1,n2))
    else:
          print("Invalid number")



     


   