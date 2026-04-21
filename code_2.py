#find the minimum between 3 no given by the user:-

a = int(input('enter 1st number: '))
b = int(input('enter 2st number: '))
c = int(input('enter 3st number: '))

if a<b and a<c:
  print('the smallest no is: ', a)
elif b<c:
  print('the smallest no is: ', b)
else: 
  print('the smallest no is: ',c)

