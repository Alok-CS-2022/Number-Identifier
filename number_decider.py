money = True
while money:  
    print("Welcome to a number decider")
    while True:
        try: 
            num1 = float(input("Enter a number : "))
            if num1 == 0:  
                print(f"Result: {num1} = Zero")
                break
            elif num1 < 0: 
                print(f"Result: {num1} = negative ") 
                break
            elif num1 > 0 :
                print(f"Result: {num1} = Positive ")
                break
        except ValueError:
            print("Hey, that's not a number! Please try again.")
    
    while True:
        status = input("Press 1 to continue or 0 to exit: ")
        if status == "1":
            break
        elif status == "0":
            print("Program ends")
            money = False
            break
        else:
            print("Invalid number entered")