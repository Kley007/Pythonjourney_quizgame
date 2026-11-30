#C'est un quiz game qui consiste à poser des questions à l'utilisateur et à chaque bonne reponse il obtient 1 point 
# et à la fin du code on affiche le score final et son pourcentage.

print("***Bienvenue dans mon jeu de quiz***")
answer = input("Voulez vous jouer? (yes/no) ")
if answer.lower() != "yes":
    quit()   
score = 0

answer = input("Quel est l'hero national d'haiti? ")

if answer.lower() == "jean jacques dessalines":
    print("Bonne reponse!")
    score += 1
else:
    print("Mauvaise reponse") 

answer = input("Quel est la date de la declaration de l'independance d'haiti? ")

if answer.lower() == "1 janvier 1804":
    print("Bonne reponse!")
    score += 1
else:
    print("Mauvaise reponse!")

answer = input("Quel est le nom de la capital d'haiti? ")
if answer.lower() == "port-au-prince":
    print("Bonne reponse!")
    score += 1
else:
    print("Mauvaise reponse!")

answer = input("Qui a decouvert Haiti? ")
if answer.lower() == "christophe colombe":
    print("Bonne reponse!")
    score += 1
else:
    print("Mauvaise reponse!")

answer = input("Quel est le premier peuple noir independantdu monde? ")
if answer.lower() == "haiti":
    print("Bonne reponse!")
    score += 1
else:
    print("Mauvaise reponse!")

print("Vous avez  " + str(score) +  "Bonne reponses !")
print("Vous avez " + str((score / 5) * 100) + "% de reponses correctes !")         