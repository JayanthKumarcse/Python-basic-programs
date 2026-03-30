n=int(input("enter a number"))   #taking input

print("You entered number:",n)  #printing you entered number

reverse=0   #intialize reverse is 0

while n>0:
    digit=n%10   #taking last digit of a number
    reverse=reverse*10+digit   #number is reversing
    n=n//10    #floor value

print("Reverse number is",reverse)   


if (temp==reverse):  #number is equal to reverse of that number
    print(reverse,"is palindrome")
else:
    print(reverse,"is not palindrome")    