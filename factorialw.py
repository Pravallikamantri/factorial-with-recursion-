x = int(input("Enter a positive number: "))
def fact(x):
    if x <= 1:
        return 1
    else:
        return x * fact(x-1)

print("factorial for the number: ", x, "is: ", fact(x))