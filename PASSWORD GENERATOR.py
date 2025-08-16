print(r'''
 ____   __    ___  ___  _    _  _____  ____  ____      ___  ____  _  _  ____  ____    __   ____  _____  ____ 
(  _ \ /__\  / __)/ __)( \/\/ )(  _  )(  _ \(  _ \    / __)( ___)( \( )( ___)(  _ \  /__\ (_  _)(  _  )(  _ \
 )___//(__)\ \__ \\__ \ )    (  )(_)(  )   / )(_) )  ( (_-. )__)  )  (  )__)  )   / /(__)\  )(   )(_)(  )   /
(__) (__)(__)(___/(___/(__/\__)(_____)(_)\_)(____/    \___/(____)(_)\_)(____)(_)\_)(__)(__)(__) (_____)(_)\_)
''')
#random.choice(list) is important in this project
import random
letters=['A','B','C','D','E','F','G','H','I','J','K','L','M','N','O','P','Q','R','S','T','U','V','W','X','Y'
        ,'Z','a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
numbers=['0','1','2','3','4','5','6','7','8','9']
special_characters=['~','@','#','$','%','^','&','*','(',')','_','-','<','>']
print('=======================================================WELCOME==================================================')
letters_num=int(input('How many letters do you want in your password?'))
numbers_num=int(input('How many numbers do you want in your password?'))
special_num=int(input('How many special characters do you want in your password?'))
password=[ ]
for i in range(1,letters_num+1):
    password.append(random.choice(letters))
for i in range(1,numbers_num+1):
    password.append(random.choice(numbers))
for i in range(1,special_num+1):
    password.append(random.choice(special_characters))
random.shuffle(password)
password=''.join(password)
print(f'Your password is\n{password}')