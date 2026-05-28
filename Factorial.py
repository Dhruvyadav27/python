number=int(input("Enter a number: "))
fac=1
for i in range(1, number+1):
    factorial=fac*i
    fac= factorial
print("The factorial of", number, "is", factorial)    