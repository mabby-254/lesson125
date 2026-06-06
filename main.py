# Question 1
num = int(input("Enter a number: "))

odd_numbers = [x for x in range(num) if x % 2 != 0]
even_numbers = [x for x in range(num) if x % 2 == 0]

print("Odd numbers:", odd_numbers)
print("Even numbers:", even_numbers)

# Question 2
fruits = ["apple", "banana", "mango", "orange", "pineapple"]

updated_fruits = [fruit.capitalize() for fruit in fruits]

print("Original fruits:", fruits)
print("Updated fruits:", updated_fruits)