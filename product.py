# Program to calculate the product of n numbers

n = int(input("Enter how many numbers you want to multiply: "))

product = 1

for i in range(n):
    num = float(input(f"Enter number {i+1}: "))
    product *= num

print("The product of the numbers is:", product)