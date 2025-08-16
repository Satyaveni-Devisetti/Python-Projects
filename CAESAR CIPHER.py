letters=['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
def encrypt(message,shiftkey):
    encrypetd=''
    message=message.lower()
    for i in message:
        if i==' ':
            encrypetd=encrypetd+' '
        else:
            x=letters.index(i)
            c=(x+shiftkey)%26
            encrypetd=encrypetd+letters[c]
    print(f'here\'s the encrypted data {encrypetd}')
        
def decrypt(message,shiftkey):
    decrypetd=''
    message=message.lower()
    for i in message:
        if i==' ':
            decrypetd=decrypetd+' '
        else:
            x=letters.index(i)
            c=x-shiftkey
            if c<0:
                c=c+26
            s=c%26
            decrypetd=decrypetd+letters[s]
    print(f'here\'s the encrypted data {decrypetd}') 
def conformation(choice):
    if choice=='e':
        message=input('Enter your messsage: ')
        shiftkey=int(input('Type the shift key: '))
        encrypt(message,shiftkey)
    elif choice=='d':
        message=input('Enter your messsage: ')
        shiftkey=int(input('Type the shift key: '))    
        decrypt(message,shiftkey)
    else:
        print('InValid choice')
    conform=input('type \'yes\' to continue, otherwise type \'no\': ')
    if conform=='yes':
        choice=input('Type \'d\' for decryption,type \'e\' for encryption: ') 
        conformation(choice)
    else:
        print('Good Bye..!!')
choice=input('Type \'d\' for decryption,type \'e\' for encryption: ') 
conformation(choice)
    
