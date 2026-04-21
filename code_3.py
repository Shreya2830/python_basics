n1 = int(input('enter 1st number: '))
n2 = int(input('enter 2nd number: '))

op = input('enter the operator you want to use: ')

if op == '+':
  print (n1 + n2)

elif op == '-':
  print(n1 - n2)

elif op == '*':
  print(n1 * n2)

# elif op == '%':
#   print(n1 % n2)

elif op == '/':
  print(n1 / n2)

elif op == '//':
  print(n1 // n2)

else:
  print("operator doesn't exist")



