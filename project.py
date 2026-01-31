balance=0

def check_balance():
    print(f"Your bank balance is {balance}")
    print("=========================== ")
    


def deposit():
    global balance
    deposit=int(input("Enter amount: "))
    if deposit<0:
        print("Enter valid number!")
    else:
        print(f"You Money->{deposit} is deposit")
        balance+=deposit
    print("=========================== ")


def withdraw():
    global balance
    withdraw=int(input("Enter withdraw amount: "))
    if balance<withdraw:
        print("Your Bank acount does't have enough money to withdraw")
    else:
        if withdraw<0:
            print("Enter valid number!")
        else:
            print(f"You successfully withdraw {withdraw} Rupess")
            balance-=withdraw
    print("=========================== ")

    
while True:
    print("1.Check Bank balance")
    # print(" ")
    print("2.Deposit Money")
    # print(" ")
    print("3.Withdraw Money")
    print("=========================== ")
    val=int(input("Enter number between (1-3): "))
    print("=========================== ")
    if val==1:
        check_balance()
    elif val==2:
        deposit()
    elif val==3:
        withdraw()
    else:
        print("Enter valid number!")
        break