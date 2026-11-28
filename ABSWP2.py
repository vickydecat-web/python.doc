import random, sys
# secret_number = random.randint(1, 15)
# print("Welcome to the Number Guessing Game!")

# for guess_count in range(1, 6):
#     guess = int(input("Guess a number between 1 and 15: "))
    
#     if guess < secret_number:
#         print("Low! Try again.")
#     elif guess > secret_number:
#         print("High! Try again.")
#     else:
#         print(f"Congratulations! You've guessed the number {secret_number} in {guess_count} attempts.")
#         break

print("ROCK--PAPER--SCISSORS")

wins = 0
losses = 0
ties = 0

while True:
    print('%s Wins, %s Losses, %s Ties' % (wins, losses, ties))
    while True:
        print(f"Enter Your Move: (r)ock (p)aper (s)cissors or (q)uit")
        player_move = input('>')
        if player_move == 'q':
            sys.exit
        if player_move == 'r' or player_move == 'p' or player_move == 's':
            break
        print(f"Type one of r,p,s or q.")

        #PLAYER'S POV
        if player_move == 'r':
            print(f'ROCK versus....')
        elif player_move == 'p':
            print(f'PAPER versus....')
        elif player_move == 's':
            print(f'SCISSORS versus....')

        #COMPUTER'S POV
        move_number = random.randint(1,3)
        if move_number == 1:
            computer_move = 'r'
            print(f"ROCK")
            
        elif move_number == 2:
            computer_move = 'p'
            print(f"PAPER")

        elif move_number == 3:
            computer_move = 's'
            print(f"SCISSORS")

        
        #RECORDING RESULTS
        if player_move == computer_move:
            print(f"TIEEEEE!")
            ties = ties + 1
        
        elif player_move == 'r' and computer_move == 'p':
            print(f"I LET YOU WIN NEWBIE!")
            wins = wins + 1
        
        if player_move == 'p' and computer_move == 's':
            print(f"TORE YOU APART!")
            losses = losses + 1
        
        if player_move == 's' and computer_move == 'r':
            print(f"AMBUSH!")
            losses = losses + 1
        
        if player_move == 'r' and computer_move == 's':
            print(f"NAHHHHH UNDIGESTIBLE!")
            wins = wins + 1
        
        if player_move == 'p' and computer_move == "r":
            print(f"MIYAUUUUU LAdLE!")
            losses = losses + 1
        
        if player_move == 's' and computer_move == 'p':
            print(f"ALASSSSS!")
            wins = wins + 1
        