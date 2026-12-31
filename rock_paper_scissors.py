import random
#loop
#ask a question (r/p/s)
#if r 
#let choose a random option for the computer
# print your choice and the computer's choice
# determine the winner
# r<p, r>s,p<s

emojis={'r':'✊','p':'✋','s':'✌️'}
choices=tuple(emojis.keys())
while True:
    userChoice=input('Rock, Paper, Scissors (r/p/s): ').lower()
    computerChoice=random.choice(choices)
    if userChoice=='r':
        print(f'You chose {emojis[userChoice]}')
        if computerChoice=='p':
            print(f'Computer chose {emojis[computerChoice]}')
            print('You lose!')
        elif computerChoice=='s':
            print(f'Computer chose {emojis[computerChoice]}')
            print('You win!')
        else:
            print(f'Computer chose {emojis[computerChoice]}')
            print('It\'s a tie!')
    elif userChoice=='p':
        print(f'You chose {emojis[userChoice]}')
        #print(f'You chose {emojis[computerChoice]}')
        if computerChoice=='s':
            print(f'Computer chose {emojis[computerChoice]}')
            print('You lose!')
        elif computerChoice=='r':
            print(f'Computer chose {emojis[computerChoice]}')
            print('You win!')
        else:
            print(f'Computer chose {emojis[computerChoice]}')
            print('It\'s a tie!')
    elif userChoice=='s':
        print(f'You chose {emojis[userChoice]}')
        if computerChoice=='r':
            print(f'Computer chose {emojis[computerChoice]}')
            print('You lose!')
        elif computerChoice=='p':
            print(f'Computer chose {emojis[computerChoice]}')
            print('You win!')
        else:
            print(f'Computer chose {emojis[computerChoice]}')
            print('It\'s a tie!')
    else:
        print('Invalid choice. Please choose r, p, or s.')
        continue
    playing=input('Do you want to continue? (y/n): ').lower()
    if playing!='y':
        break
        
