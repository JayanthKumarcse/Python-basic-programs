#take input of a number
n=int(input("enter a number"))

#initialize factorial
factorial=1

#Repeating the code until n value executed
for i in range(1,n+1):
    factorial=factorial*i

#printing the factoria number
print("Factorial is:",factorial)    