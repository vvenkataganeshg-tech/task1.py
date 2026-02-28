
try:
    x=int(input("enter one number to check even or odd:"))

    if x%2==0:
        print('it is an even number')
    else:
        print('it is an odd number')
except Exception as e:
    print('please enter a integer number?')
