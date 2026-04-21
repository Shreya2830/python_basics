# find the sum of a 3 digit no entered by the user:-

num = int(input("enter 3 digit no: "))
a = num%10
num = num//10

b = num%10
num = num//10

c = num%10

print(a+b+c)