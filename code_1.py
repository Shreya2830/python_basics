#if else code of email and password


email = input('enter your email: ')
password = input('enter your password: ')

if email == 'shreya@gmail.com' and password == '1234':
    print('welcome! you are logged in!!')

elif email == 'shreya@gmail.com' and password != '1234':
    print("incorrect password!")
    password = input('try again your password: ')
    
    if password == '1234':
        print('finally you are logged in!!!')
    else:
        print("wrong password")

else:
    print('wrong email')