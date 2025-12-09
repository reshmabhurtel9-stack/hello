number=int(input('enter a number:'))
if number>0:
    print('the number is positive')
elif number<0:
    print('the number is negative')
else:
    print('the number is zero')

num1=int(input('enter first number:'))
num2=int(input('enter second number:'))
num3=int(input('enter third number:'))
if num1==num2 and num2==num3 and num1==num3:
    print('all number are equal.')
elif num1==num2 or num2==num3 or num1==num3:
    print('two number are equal.')
else: 
    print('all number are different.')

          
num=int(input("enter a number"))
if num%7==0:
    print("the number id divisible by 7")
else:
    print("the number is not divisible by 7")
    
floor=int(input("enter a floor:"))
if floor<5:
    print("lift should go down.")
elif floor>5:
    print("lift should go up.") 
else:
    print("lift should stay at current floor.")



