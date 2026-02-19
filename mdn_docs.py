import random
value = random.randint(1,100)
attempt=0
n=int(input("Enter a value between 1 and 100:"))
attempt=1
while(n!=value):
    if(n<value):
        n= int(input("Enter a bigger number:"))
        attempt+=1
    elif(n>value):
        n=int(input("Enter a smaller number:"))
        attempt+=1
print("You got the correct number in",attempt,"attempts")