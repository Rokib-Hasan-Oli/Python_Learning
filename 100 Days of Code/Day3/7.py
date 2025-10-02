# Congratulations, you've got a job at Python Pizza! Your first job is to build an automatic pizza order program.
# Based on a user's order, work out their final bill.

#          Small pizza (S): $15
#          Medium pizza (M): $20
#          Large pizza (L): $25

#Add pepperoni for small pizza (Y or N): +$2

#          Add pepperoni for medium or large pizza (Y or N): +$3
#          Add extra cheese for any size pizza (Y or N): +$1

# Example Input
# L
# Y
# N
# Example Output
# Thank you for choosing Python Pizza Deliveries!
# Your final bill is: $28.

print("Thank you for choosing Python Pizza Deliveries!")
size = input() # What size pizza do you want? S, M, or L
add_pepperoni = input() # Do you want pepperoni? Y or N
extra_cheese = input() # Do you want extra cheese? Y or N
# 🚨 Don't change the code above 👆
# Write your code below this line 👇
Bill= 0
Order = str(input())
# Based on a user's order, work out their final bill.
if Order=="S":
  Bill +=15
  # Add pepperoni for small pizza (Y or N):
  Order = str(input())
  if Order=="Y":
    Bill +=2
elif Order=="M":
  Bill +=20
  # Add pepperoni for small pizza (Y or N):
  Order = str(input())
  if Order=="Y":
    Bill +=3
else: 
  Bill +=25
  # Add pepperoni for small pizza (Y or N):
  Order = str(input())
  if Order=="Y":
    Bill +=3
# Add extra cheese for any size pizza (Y or N):
Order = str(input())
if Order=="Y":
  Bill +=1
print("Thank you for choosing Python Pizza Deliveries!")
print(f"Your final bill is: ${Bill}.")