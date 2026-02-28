num=int(input('enter a number to check it a armstrong number or not:'))
rem=0
num1=num
amg=0
digit=len(str(num))
while num>0:
    rem=num%10
    amg=amg+rem**digit
    num=num//10
    print(num)
    print(f'reminder:{rem}')
print(f'amg number :{amg}')
print(type(amg))
if amg == num1:
    print('it is a amg number')
else:
    print('it is not a amg number')