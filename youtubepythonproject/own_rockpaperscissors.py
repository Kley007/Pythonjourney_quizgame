import random 

user_wins = 0
computer_wins = 0
draws = 0
options = ['rock', 'papers', 'scissors']

while True:
    user_input = input('Entrer papier, pierre. scissors ou Q pour quitter:  ').lower()
    if user_input == 'q':
        break

    if user_input not in options:
        continue

    random_number = random.randint(0,2)
    computer_pick = options[random_number]
    print('La machine a choisi', computer_pick + '.')


    if user_input == 'rock' and computer_pick == 'scissors':
        print('Vous avez gagnez!')
        user_wins += 1
    elif user_input == 'rock' and computer_pick == 'rock':
        print('Egalité!')
        draws += 1
    elif user_input == 'paper' and computer_pick == 'rock':
        print('Vous avez gagnez!')
        user_wins += 1
    elif user_input == 'paper' and computer_pick == 'paper':
        print('Egalite!')
        draws += 1
    elif user_input == 'scissors' and computer_pick == 'paper':
        print('Vous avez gagnez!')
        user_wins += 1
    elif user_input == 'scissors' and computer_pick == 'scissors':
        print('Egalite!')
        draws += 1
    else:
        print('Vous avez perdu!')
        computer_wins += 1

print('Vous avez gagnez ', user_wins, 'fois.')
print('La machine a gagné', computer_wins, 'fois.')
print('Il y a eu', draws, 'égalités.')
print('Au revoir!')