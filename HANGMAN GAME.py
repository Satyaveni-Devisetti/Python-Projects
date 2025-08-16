import random
import hangmanstages
print('\n')
print('========================WELCOME TO THE HANGMAN GAME=========================')
print(hangmanstages.stages[0])
print('In this hangman game you have to guess the word before lost the lives')
print('Good Luck..!!!')
words=['greenpea','spinach','bittergourd','pumpkin','greenbellpepper']
word=random.choice(words)
words_list=list(word)
#print(word)
underscore_list=['_']*len(word)
print(underscore_list)
lives=6
game_over=False    
while not game_over:
    print('\n')
    letter=input('Enter the letter:').lower()
    if letter in word:
        print('Your letter is in the word')
        for i in range(len(word)):
            if words_list[i]==letter:
                underscore_list[i]=letter
        print(underscore_list)
    if letter not in word:
        print('your guessed letter is not in the word')
        print(underscore_list)
        lives=lives-1
        print(hangmanstages.stages[lives])
        
    if lives==0:
        print('YOU LOSE THE GAME')
        game_over=True

    if '_' not in underscore_list:
        game_over=True
        print('CONGRATULATIONS, YOU WON THE GAME')
print('The word is',word)