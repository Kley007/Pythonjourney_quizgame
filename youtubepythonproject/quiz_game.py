#Project1
#ask the user a bunch of question if they give us the right answer to these questions we gonna add one to their score
# and at the end of the program we gonna print out what they have got out of the number of questions  

print("***Welcome to my quiz game***")

playing = input("Do you want to play? ")

if playing.lower() != "yes":
    quit()

print("Okay! Let's play!")
score = 0

answer = input("What does CPU stand for? ")

if answer.lower() == "central processing unit":
    print("Correct!")
    score += 1
else:
    print("Mauvaise reponse")  

answer = input("What does GPU stand for? ")

if answer.lower() == "graphics processing unit":
    print("Correct!")
    score += 1
else:
    print("Mauvaise reponse") 

answer = input("What does RAM stand for? ")

if answer.lower() == "random access memory":
    print("Correct!")
    score += 1
else:
    print("Mauvaise reponse") 

answer = input("What does PSU stand for? ")

if answer.lower() == "power supply unit":
    print("Correct!")
    score += 1
else:
    print("Mauvaise reponse") 


print("You got " + str(score) + " questions correct!")
print("You got " + str((score / 4) * 100) + "% questions correct!")
