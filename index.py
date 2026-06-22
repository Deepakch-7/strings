# 1. Sum of Digits

n = 1234
temp = n
s = 0

while temp:
    s += temp % 10
    temp //= 10

print("Sum of Digits =", s)


# 2. Reverse a Number

n = 1234
temp = n
rev = 0

while temp:
    rev = rev * 10 + temp % 10
    temp //= 10

print("Reverse =", rev)


# 3. Count Digits in a Number

n = 12345
temp = n
count = 0

while temp:
    count += 1
    temp //= 10

print("Count Digits =", count)


# 4. Check Even or Odd

n = 17

if n % 2 == 0:
    print("Even")
else:
    print("Odd")


# 5. Check Prime Number

n = 13

if n < 2:
    print("Not Prime")

else:

    for i in range(2, int(n ** 0.5) + 1):

        if n % i == 0:
            print("Not Prime")
            break

    else:
        print("Prime")


# 6. Find Factorial

n = 5

fact = 1

for i in range(1, n + 1):
    fact *= i

print("Factorial =", fact)


# 7. Find Factors

n = 12

print("Factors are:")

for i in range(1, n + 1):

    if n % i == 0:

        print(i, end=" ")

print()


# 8. Check Palindrome Number

n = 121

temp = n

rev = 0

while temp:

    rev = rev * 10 + temp % 10

    temp //= 10

if n == rev:

    print("Palindrome")

else:

    print("Not Palindrome")


# 9. Check Armstrong Number

n = 153

temp = n

digits = len(str(n))

s = 0

while temp:

    digit = temp % 10

    s += digit ** digits

    temp //= 10

if s == n:

    print("Armstrong")

else:

    print("Not Armstrong")


# 10. Find GCD (HCF)

a = 12

b = 18

while b:

    a, b = b, a % b

print("GCD =", a)