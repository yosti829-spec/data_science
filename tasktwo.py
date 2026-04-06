#Find the largest number in a list

"""def largest(numbers):
    biggest = numbers[0]
    
    for x in numbers:
        if x > biggest:
            biggest= x
    
    return largest

var = input("Enter numbers separated by space: ")
numbers = list(map(int, var.split()))

largest_number = largest(numbers)

print("The largest number is: " , largest_number)"""



list=[]
n=int(input("enter a number:"))
for i in range(n):
    number=int(input("enter a number:"))
    list.append(number)
print(max(list))
