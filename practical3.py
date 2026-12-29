# 1. SUM OF DIGITS
n = int(input("Enter a number: "))
sum = 0
while n > 0:
    digit = n % 10
    sum = sum + digit
    n = n // 10
print("Sum of digits:", sum)


# 2.REVERSE OF A NUMBER
n = int(input("Enter a number: "))
rev = 0
while n > 0:
    digit = n % 10
    rev = rev * 10 + digit
    n = n // 10
print("Reverse:", rev)


# 3.PALINDROME NUMBER
n = int(input("Enter a number: "))
temp = n
rev = 0
while n > 0:
    digit = n % 10
    rev = rev * 10 + digit
    n = n // 10
if temp == rev:
    print("Palindrome Number")
else:
    print("Not a Palindrome Number")


# 4.ARMSTRONG NUMBER
n = int(input("Enter a three-digit number: "))
temp = n
sum = 0
while n > 0:
    digit = n % 10
    sum = sum + digit ** 3
    n = n // 10
if temp == sum:
    print("Armstrong Number")
else:
    print("Not an Armstrong Number")


# 5.PRIME NUMBERS IN RANGE
start = int(input("Enter starting number: "))
end = int(input("Enter ending number: "))
print("Prime numbers are:")
for n in range(start, end + 1):
    if n > 1:
        for i in range(2, n):
            if n % i == 0:
                break
        else:
            print(n, end=" ")


# 6.GCD OF TWO NUMBERS
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
while b != 0:
    temp = b
    b = a % b
    a = temp
print("GCD is:", a)


# 7.FIBANOCCI SERIES
n = int(input("Enter number of terms: "))
a = 0
b = 1
print("Fibonacci Series:")
for i in range(n):
    print(a, end=" ")
    c = a + b
    a = b
    b = c