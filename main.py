import logging as lg
import send_single_email
lg.basicConfig(
    filename="app.log",
    level=lg.DEBUG,
    format="[%(asctime)s - %(levelname)s-] - %(message)s"
)
operations = (
    "1. Balance\n",
    "2. Withdraw\n",
    "3. Deposit\n",
    "4. Transfer\n",
    "5. History\n",
    "6. Exit\n"
)

account_table = {12345: 6789, 123456: 6789}

users_table = {
    12345: ["Bindu", "himabindhuvaddevolu@gmail.com", 10000],
    123456: ["Hima", "bindhuvaddedvolu@gmail.com", 3000]
}
def send_email_alert(to_email, subject, body):
    try:
        send_single_email.single_sender(
            to_email=to_email,
            subject=subject,
            body=body
        )
        lg.info(f"email send successfully to {to_email}")
    except Exception as e:
        lg.warning(f"Failed to send email to {to_email}. Error: {e}")
def valid_user(user_name:int,password:int):
    lg.debug("User in login page")
    if user_name in account_table:
        if account_table[user_name] == password:
            lg.info("User successfully logined")
            print("User successfully logined")
            return True
        else:
            lg.warning("Please check yourlogin credentials")
            return False
    else:
        lg.warning("Please check your login credentials")
        print("Please check your login credentials")
        return False

def balance(user_name):
    lg.info("User in login page")
    if user_name in users_table:
        amount = users_table[user_name][2]
        lg.info(f"{user_name} current balance is {amount}")
        print(f"{user_name} current balance is {amount}")
        subject = "Balance Alert"
        body = f"Your account balance is {amount}"
        send_email_alert(users_table[user_name][1], subject, body)
    else:
        lg.warning("User not found")
        print("User not found")
def withdraw(user_name):
    lg.info("User in withdraw page")
    amount = users_table[user_name][2]
    withdraw_amount = int(input("Enter withdraw amount: "))
    if amount >= withdraw_amount:
        users_table[user_name][2] -= withdraw_amount
        lg.info(f"{withdraw_amount} withdrawn successfully. Current balance: {users_table[user_name][2]}")
        print(f"{withdraw_amount} withdrawn successfully. Current balance: {users_table[user_name][2]}")
        subject = "Withdrawal Alert"
        body = f"Your account was debited by {withdraw_amount}. Remaining balance: {users_table[user_name][2]}"
        send_email_alert(users_table[user_name][1], subject, body)
    else:
        lg.warning("Insufficient balance")
        print("Insufficient balance")
def deposit(user_name:int):
    lg.info("User in deposit page")
    deposit_amount = int(input("Enter deposit amount: "))
    if user_name in users_table:
        users_table[user_name][2] += deposit_amount
        print(f"{deposit_amount} deposited successfully. Current balance: {users_table[user_name][2]}")
    # Auto email alert
        subject = "Deposit Alert"
        body = f"Your account was credited with {deposit_amount}. Current balance: {users_table[user_name][2]}"
        send_email_alert(users_table[user_name][1], subject, body)
def transfer(user_name):
    lg.info("User in transfer page")
    receiver_account = int(input("Enter Receiver account number: "))
    amount = int(input("Enter amount: "))
    if receiver_account in users_table:
        if users_table[user_name][2] >= amount:
            users_table[user_name][2] -= amount
            users_table[receiver_account][2] += amount
            lg.info(f"{amount} transferred successfully. Current balance: {users_table[user_name][2]}")
            print(f"{amount} transferred successfully. Current balance: {users_table[user_name][2]}")
            send_email_alert(
                users_table[user_name][1],
                "Transfer Debit Alert",
                f"Your account was debited by {amount}. Remaining balance: {users_table[user_name][2]}"
            )
            send_email_alert(
                users_table[receiver_account][1],
                "Transfer Credit Alert",
                f"Your account was credited with {amount}. Current balance: {users_table[receiver_account][2]}"
            )
        else:
            print("Insufficient balance")
    else:
        print("Receiver account not found")

# history function
def history(user_name):
    lg.info("user in history page")
    print("History function under development process...")
    pass
# exit function
def exit_fun():
    lg.info("user in  exit page")
    print("Successfully exited, thankyou for using codegnan online banking")
    return True
    pass
# chooseoperation function 
def choose_operation(account_no,choice):
    lg.info(f"Selected operation is-{operations[choice-1]}")
    val = False
    if choice==1:
        balance(user_name=account_no)
    elif choice== 2:
        withdraw(user_name=account_no)
    elif choice== 3:
        deposit(user_name=account_no)
    elif choice== 4:
        transfer(user_name=account_no)
    elif choice== 5:
        history(user_name=account_no)
    elif choice== 6:
        val = exit_fun()
    else:
        print("Please select between(1-6)")
    if val:
        return val
if __name__ == "__main__":
    print("Welcome to the online codegnan Banking")
    lg.info("Welcome to the online codegnan Banking")
    account_no = int(input("Please, enter account number: "))
    pin = int(input("Please, enter pin number: "))
    lg.info(f"User credentials are {account_no} and {pin}")
    while True:
        if valid_user(user_name=account_no,password=pin):
            print(*operations)
            lg.info(operations)
            choice = int(input("Please select operation (1-6): "))
            exit_fun_val = choose_operation(account_no=account_no, choice=choice)
            if exit_fun_val:
                break
        else:
            lg.warning("User not found, please check with your login credentials")
            print("User not found, please check with your login credentials")
            break