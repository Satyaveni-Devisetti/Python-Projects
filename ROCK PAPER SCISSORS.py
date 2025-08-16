#✊ 📃 ✂️
import random
import sys
print(r'''
 ____  _____  ___  _  _    ____   __    ____  ____  ____    ___   ___  ____  ___  ___  _____  ____  ___ 
(  _ \(  _  )/ __)( )/ )  (  _ \ /__\  (  _ \( ___)(  _ \  / __) / __)(_  _)/ __)/ __)(  _  )(  _ \/ __)
 )   / )(_)(( (__  )  (    )___//(__)\  )___/ )__)  )   /  \__ \( (__  _)(_ \__ \\__ \ )(_)(  )   /\__ \
(_)\_)(_____)\___)(_)\_)  (__) (__)(__)(__)  (____)(_)\_)  (___/ \___)(____)(___/(___/(_____)(_)\_)(___/

''')
print('===================================WELCOME==================================')

print('0-->✊-->Rock')
print('1-->📃-->Paper')
print('2-->✂️-->Scissor')

user_choice=int(input('Ente your choice:'))
if user_choice==0:
    print('Your choice is Rock ✊')
elif user_choice==1:
    print('Your choice is Paper 📃')
elif user_choice==2:
    print('Your choice is Scissor ✂️')
else:
    print('Invalid Choice')
    sys.exit()

computer_choice=random.randint(0,2)

if computer_choice==0:
    print('Computer choice is Rock ✊')
elif computer_choice==1:
    print('Computer choice is Paper 📃')
elif computer_choice==2:
    print('Computer choice is Scissor ✂️')
    
if user_choice==computer_choice:
    print('Tie')
elif user_choice==0 and computer_choice==2:
    print('You Win')
elif user_choice==2 and computer_choice==0:
    print('Computer Win')
elif computer_choice>user_choice:
    print('Cmputer Win')
elif user_choice>computer_choice:
    print('You Win')
    

  
    
    
