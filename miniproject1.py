
def check_balance(balance):
    print(f'Your current balance is: {balance}')
def deposit(balance):
    try:
      amount1 = int(input("Enter amount you want to deposit:"))
      if amount1 <= 0:
          print("Amount must be greater than 0")
      else:
           balance = balance + amount1
           print(f'Amount of {amount1} has been successfully deposited')
    except ValueError:
        print("Invalid input")
    return balance
def withdraw(balance):

    try:
      amount2 = int(input('Enter amount you want to withdraw:'))
      if amount2 <= 0:
         print("Amount must be greater than 0")
      elif balance < amount2:
         print("Insufficient balance")
      else:
         balance = balance - amount2
         print(f'Amount of {amount2} has been successfully withdrawn')
    except ValueError:
        print("Invalid input")
    return balance

def main():
    balance = 0
    while True:
        print('ATM Simulation')
        print('1.Deposit money \n2.Withdraw money \n3.Check balance \n4.Exit')
        try:
          choice = int(input('Choose the task you want to perform:'))
          if choice == 1:
            balance = deposit(balance)
          elif choice == 2:
            balance = withdraw(balance)
          elif choice ==3:
            check_balance(balance)
          elif choice == 4:
            print('Exit')
            break
        except ValueError:
            print('Invalid input')
main()




