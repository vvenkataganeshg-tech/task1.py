pal=input("enter anything to check it is palindrome or not:")

if pal==pal[::-1]:
    print('it is a palindrome')
else:
    print('it is not a palindrome')



print(type(pal))