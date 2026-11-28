#simple calculator 
try :
    num1 = float(input("Enter your 1st number :"))
    num2 = float(input("Enter your second number :"))

#Arithmatic operations 
    print("\nChoose an operation :")    
    print("1. Addition ")
    print("2. Subtraction ")
    print("3. Multiplication ")
    print("4. division ")

    choice = input("Enter your choice : ")

    if choice == "1":
        print("Addition : ",num1 + num2)
    elif choice == "2":
        print("Subtraction :",num1 - num2)
    elif choice == "3":
        print("Multiplication :",num1 * num2)
        
    elif choice == "4":
        if num2 == 0:
            print("Eror . cannot devide by zero  ")
        else :
            print("Devision : ",num1 / num2)

except ValueError:
    print("invalid number : give  a valid num")

except Exception as e :
    print("An error occured .",e)