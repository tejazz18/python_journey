import random
rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''
def __win(a,b):
    return (a==0 and b==2) or (a==1 and b==0) or (a==2 and b==1)
game=[rock,paper,scissors]
u=int(input("What do you choose? Type 0 for Rock, 1 for Paper or 2 for Scissors.\n"))
while 0>u or u>2:
    u=int(input("Are you Bullari??? TYPE 0 OR 1 OR 2\n"))
print ("Computer's choice: \n")
c=random.randint(0,2)
print(game[c])
if u==c:
    print("It's a draw!")
elif __win(u,c):
    print("You won! You must be Tej.")
else:
    print("You are dumb just like Bullari.")
