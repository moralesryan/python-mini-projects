import os
import random 

#to clear the terminal everytime it runs!
os.system("cls" if os.name == "nt" else "clear")

#lists of responses
responses = ["Yes definitely", "Just send it!", "HECK nah!", "Mmm idk about that lil bro", "Bro idek, try again later!", "Nah I think you deserve better fam", "Aight go for it", "I don't care if you do it or nah!", "Gimme a break!", "For sure!", "Do it!", "You need to think through it a little more", "I wouldn't do it", "Okay! Lmk how it goes!"]

#welcome message
print('🎱 The all-knowing 8-Ball awakens... Ask, and the universe shall answer.')

#user's input
question = input("What do you wanna know? ")

#length_of_list = print(len(responses)) #to know how many responses we got in the responses list
#14-1 = 13 indexes

if question:
    random_response = random.randint(0, 13) #UPDATE THE RANDINT IF YOU ADD MORE RESPONSES!
    print(responses[random_response])
else:
    print("Oh man you're so boring! Anyway come back soon!")

