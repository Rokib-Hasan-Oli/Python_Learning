balance = 1000 
def withdraw(amount) :
   if balance >= amount:
      newBalance = balance - amount
   print("New Balance =", newBalance)

withdraw(200)
print("Current value of balance =", balance)
