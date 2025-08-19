import logging as lg
lg.basicConfig(
    filename="app.log",
    level=lg.DEBUG,
    format = "[%(asctime)s - %(levelname)s] - %(message)s"
)
#total operations
operations=(
    "1. Balance\n",
    "2. withdraw\n",
    "3.deposite\n",
    "4. Transfer\n",
    "5.History\n",
    "6.exit\n"

)
#account table
account_table ={
    12345:6789,
    12345:6789
}
#users table
users_table = {
    12345:["Snehalatha","snehasrinivas@198.com",1000],
    123456:["sneha","@gmail.com",2500]}


#checking valid user
def valid_user(user_name:int,password:int):
    lg.debug("user in login page") 
    if user_name  in account_table:
        if account_table[user_name] ==password:
            lg.info("user succesfully login")
            return True
        else:
            lg.warning("please check your login credentials")
            print("please enter your login credentials")
            return False
    else:
        lg.warning("please check your login creditionals")
        print("please check your login credtionals")
        return False
    
#balence function
def balence(user_name):
    lg.info("user in balance page")
    if user_name in user_table:
        amount=user_table[user_name][2]
        lg.info(f"{user_name} user current balence is {amount}")
        print(f"{user_name} user current balence is {amount}")
    else:
        lg.warning("user not found")
        print("user not found")    
            


#withdraw function
def withdraw(user_name):
    lg.debug("user in deposite page")
    amount = users_table[user_name][2]
    withdraw_amount = int(input("please enter withdraw amount:"))
    if amount >=withdraw_amount:
        users_table[user_name][2]-=withdraw_amount
        lg.info(f'{withdraw_amount} withdraw successful and current balance is{users_table[2]}')
        print(f'{withdraw_amount} withdraw successful and current balance is{users_table[2]}')

    else:
        lg.warning("Insuffient amount")
        print("Insuffient amount") 
        pass

#deposite function
def deposite(user_name):
    lg.debug("user in deposite page")
    if user_name in users_table:
        users_table[user_name][2] +=deposite_amount
        lg.info(f'{deposite_amount} deposite succesful and current balance is {user_table}[2]')
        print(f'{deposite_amount} deposite succesful and current balance is {user_table}[2]')
    else:
        lg.warning("user not found")
        print("user not found")    
        

#transcation function
def transfer(user_name):
    lg.info("user in transfer page")
    recevier_account = int(input("Enter Recevier account number:"))
    amount=int(input("Enter amount:"))
    lg.info(f"recevier account is {recevier_account} and amount is{amount}")
    current_amount = users_table[user_name][2]
    if recevier_account in users_table:
        if current_amount >=amount:
            #amount updation in users table
            users_table[user_name][2]-= amount
            users_table[recevier_account][2] +=amount
            lg.info(f'{amount} transfer successfully and current balence is{users_table[user_name][2]}')
            print(f'{amount} transfer successfully and current balence is{users_table[user_name][2]}')

        else:
            lg.warning("Insufficent amount")
            print("Insufficient amount")
    else:
        lg.warning(f'{recevier_account} not found')
        print(f'{recevier_account} not found')           


#history function
def history(user_name):
    lg.info("user in history page")
    print("History function under development process....")
    

#exit function
def exit_fun():
    lg.info("user in exit page")
    print("successfully exited,thankoy for using codegnan online bank services")
    return True
    

#chose_operation function
def chose_operation(account_no, choice):
    lg.info(f"selected operation is {operations[choice-1]}")
    val = False
    if choice == 1:
        balence(user_name= account_no)
    elif  choice == 2:
        withdraw(user_name= account_no)    
    elif choice == 3:
         deposite(user_name= account_no)    
    elif choice == 4:
        transfer(user_name= account_no) 
    elif choice == 5:
        history(user_name= account_no)
    elif choice == 6:
        val = exit_fun()
    else:
        print("please select between 1-6")
        if val:
            return val


if __name__ == "__main__":
    print("welcome to the online codegnan Banking")
    lg.info("welcome to the online codegnan Banking")
    account_no = int(input("please,enter account number:"))
    pin =int(input("please enter pin number:"))
    lg.info(f"user creditionals are{account_no} and {pin}")
    while True:
        if valid_user(user_name=account_no,password=pin):
            print(*operations)
            lg.info(operations)
            choice =int(input("please selcet operation(1-6):"))
            exit_fun_val = chose_operation(account_no = account_no, choice = choice)
            if exit_fun_val:
                break
        else:
            lg.warning("user not found,please check with your login credentials")
            print("user not found,please check with your login credentials")
            break

