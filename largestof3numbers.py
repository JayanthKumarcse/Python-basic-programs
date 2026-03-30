#Take num1 input
num1=int(input("enter a number"))

#Take num2 input
num2=int(input("enter a number"))

#Take num3 input
num3=int(input("enter a number"))

#checking of num1 is greater
if (num1>num2 & num1>num3):
    print("largest is num1:",num1)

##checking of num2 is greater
elif (num2>num1 & num2>num3):
    print("largest is num2:",num2)

##checking of num3 is greater
else:
    print("largest is num3:",num3)    