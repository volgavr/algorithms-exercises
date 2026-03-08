# определяет, является ли целое неотрицательное число (!) симметричным (палиндромом)

def is_symmetric(n):
    original = n
    reversed_num = 0

    while n > 0:
        digit = n % 10
        reversed_num = reversed_num * 10 + digit
        n //= 10

    return original == reversed_num

while True:
    try:
        n = int(input("Input a number: "))
        break
    except ValueError:
        print("Sorry, it's not a number.")

if is_symmetric(n):
    print("It is a symmetric!")
else:
    print("Number is not symmetric.")