#Check if a number is prime

"""def is_prime(n):
    if n <= 1:
        return False
    
    for i in range(2, n):
        if n % i == 0:
            return False
    
    return True

num = int(input("Enter a number: "))

if is_prime(num):
    print(num,"is Prime number")
else:
    print(num,"is Not a prime number")"""


num = int(input("Enter a number: "))
if num==1 or num==0:
    print("1 and 0 is not a prime number")
if num >1:
    for i in range(2, num):
        if num % i ==0:
            print(num,"is not a prime number")
            break
    else:
        print(num,"is a prime number")

