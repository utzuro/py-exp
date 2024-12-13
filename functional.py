numbers = [1, 2, 44, 42, 89, 12, 0, 44, 82, 13, 14, 11, 19, 1024, 1]

print("Numbers: ", numbers)

# MAP
doubled: list[int] = []

for number in numbers:
    doubled.append(number*2)

print("Doubled numbers: ", doubled)

#       |
#       V

def double(x):
    return x*2

doubled = list(map(double, numbers))

# The same as
#       |
#       V

doubled = [x*2 for x in numbers]

#--------------------------------------------------------------#

# FILTER

even = []

for number in numbers:
    if number % 2 == 0:
        even.append(number)

print("Even numbers: ", even)

#       |
#       V

def is_even(x):
    return x % 2 == 0

even = list(filter(is_even, numbers))

# The same as
#       |
#       V

even = [x for x in numbers if x % 2 == 0]


#--------------------------------------------------------------#

# COMBINATIONS

is_any_even = any(map(is_even, numbers))
print("is any even? -- ", is_any_even)

is_all_even = all(map(is_even, numbers))
print("is all even? -- ", is_all_even)

