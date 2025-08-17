
# SAYI TAHMİN OYUNU 
import random

random_number = random.randint(1,100)
reamining_attempts = 5          # Geriye kalan girişim
score = 100
attempt_count = 0              # Girişim Sayısı
print(" Please you guess a number between 1 and 100")
print(f"Your starting score {score}")


while(reamining_attempts > 0):
    guess = int(input("Please your guess a number :"))
    if(guess < 1 or guess > 100):
        print("Please ! Enter a number between 1 and 100")
        continue
    attempt_count += 1
    if(guess == random_number):
        print(f"Nice ! Your guessed the number correctly on your {attempt_count}. attempt ")
        print(f"Your total score: {score}")
        break
    elif(guess < random_number):
        print("Try a larger number please.")
    else:
        print("Try a smaller number please.")
        
    reamining_attempts -= 1
    score -= 20
    
    if(reamining_attempts > 0):
        print(f"Reamining attempts: {reamining_attempts}")
        print(f"Current score: {score}")
    else:
        print("Unfortunately ! You no longer have the right to try")
        print(f"Score : {score}")
    
