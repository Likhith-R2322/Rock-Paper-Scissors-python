import random
import time
class RPS:
    def __init__(self):
        self.m1=0
        self.m2=0
        print("ARE YOU READY TO PLAY A GAME [ROCK PAPER SCISSOR] WITH ME")
        print("THE GAME IS UPTO 5 POINTS")
    def rps(self):
       while self.m1 < 5 and self.m2 < 5:
            choices = {1:"ROCK 🪨",2:"PAPER 📄",3:"SCISSOR ✂️"}
            num1=int(input("enter 1 for ROCK 🪨\nenter 2 for PAPER 📄\nenter 3 for SCISSOR  ✂️\nnum1= "))
            print("Computer choosing")
            time.sleep(1)
            print("Rock...")
            time.sleep(1)
            print("Paper...")
            time.sleep(1)
            print("Scissor...")
            time.sleep(1)
            num2=random.randint(1,3)
            if num1 not in [1,2,3]:
                print("Invalid choice")
                continue
            print("Computer chose:", choices[num2])
            print("You chose:", choices[num1])
            if num1==num2:
               print("tie!")
            elif (num1 == 1 and num2 == 3) or (num1 == 2 and num2 == 1) or (num1 == 3 and num2 == 2):
                print("point goes to you")
                self.m1+=1
            else:
               print("point is mine")
               self.m2+=1
            print("Score -> You:", self.m1, "Computer:", self.m2)
    def rps1(self):
        if self.m1>self.m2:
           print(f"🎉 you won at {self.m1} points 🎉")
        elif self.m1<self.m2:
           print(f"🤖 computer won at {self.m2} points")
        else:
            print("match was tie!")
   
h=RPS()
while True:
    h.rps()
    h.rps1()
    again=input("you need to play again , same rule , tell YES or NO : ").upper()
    if again=='NO':
        break
    h.m1=0
    h.m2=0

