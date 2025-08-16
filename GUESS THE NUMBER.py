import random
print(r'''

                                      __   __                                      __               
   ____ _ __  __ ___   _____ _____   / /_ / /_   ___     ____   __  __ ____ ___   / /_   ___   _____
  / __ `// / / // _ \ / ___// ___/  / __// __ \ / _ \   / __ \ / / / // __ `__ \ / __ \ / _ \ / ___/
 / /_/ // /_/ //  __/(__  )(__  )  / /_ / / / //  __/  / / / // /_/ // / / / / // /_/ //  __// /    
 \__, / \__,_/ \___//____//____/   \__//_/ /_/ \___/  /_/ /_/ \__,_//_/ /_/ /_//_.___/ \___//_/     
/____/                                                                                              
     
      ''')
print('Let me think of a number between 1 and 50...')
cn = random.randint(1, 50)

def difficulty_level(level):
    global attempts
    if level == 'easy':
        attempts = 10
        print('You have 10 attempts to guess the number. All the best!')
    elif level == 'hard':
        attempts = 5
        print('You have 5 attempts to guess the number. All the best!')
    else:
        print('You have entered an invalid difficulty level. Please try again.')
        level = input('Choose a difficulty level (type \'easy\' or \'hard\'): ').lower()
        difficulty_level(level)

level = input('Choose a difficulty level (type \'easy\' or \'hard\'): ').lower()
difficulty_level(level)

def guess_the_number():
    i = 1
    while i <= attempts:
        a = int(input('Make a guess: '))
        if a < cn:
            print('Too low.')
        elif a > cn:
            print('Too high.')
        else:
            print('Congratulations! You won the game! 🎉🥳')
            return
        if i == attempts:
            print('You have no attempts left. 🙁')
        else:
            print(f'You have {attempts - i} attempts remaining.')
        i += 1
    print(f'You have used all attempts. You lost the game! The number was: {cn}')

guess_the_number()
