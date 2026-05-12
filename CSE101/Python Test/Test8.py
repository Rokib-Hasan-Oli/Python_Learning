balance = 1000 # A global varaible
def withdraw(amount) :
   global balance # This function intends to
        # update the global balance variable
   if balance >= amount:
      balance = balance - amount

print(balance)
withdraw(200)
print(balance)
