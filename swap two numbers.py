a =int(input('enter the no: '))
b = int(input('enter the no: '))
print(a,b)

'''method 1

temp = a
a=b
b=temp
print(a,b)'''


''' method2
a,b=b,a
print(a,b)'''
''' method 3'''
a=a+b
b=a-b
a=a-b
print(a,b)
