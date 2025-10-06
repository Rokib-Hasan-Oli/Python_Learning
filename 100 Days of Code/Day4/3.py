import random
Luck_Score = random.random()*100
print (f"Your Luck Score {Luck_Score}")

if Luck_Score >=80:
    print("Very Good Luck")
elif Luck_Score >=60:
    print("Good Luck")
elif Luck_Score >=50:
    print("May be Luck")
elif Luck_Score >=20:
    print("Bad Luck")
else:
    print("Very bad Luck")
