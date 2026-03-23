import time
def run():
    print("------------------------------------------------------------")
    print("Welcome to my basic calculator!")
    num_1=int(input("What is the first number? "))
    num_2=int(input("What is the second number? "))
    op=int(input("1. add 2. subtract 3. multiply 4. divide.(Choose 1-4) "))
    print("------------------------------------------------------------") 
    if  op == 1:
        print(f"{num_1+num_2} is your answer!")
    elif op == 2:
        print(f"{num_1-num_2} is your answer!")
    elif op == 3:
        print(f"{num_1*num_2} is your answer!")
    elif op == 4:
        print(f"{num_1/num_2} is your answer!")
    else:
        print("You did not choose an option.")
    print("------------------------------------------------------------")
    again=int(input("Do you want to run the calc again?(1-yes 2-no) "))
    if again == 1:
        run()
    else:
        print("Have a good day!")
run()