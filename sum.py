import logging
logging.basicConfig(filename='add.log',level=logging.DEBUG)


x=int(input("enter one number to add :"))
y=int(input("enter another number to add:"))
z=x+y

logging.info('this is the sum of the x and y: %d',z)