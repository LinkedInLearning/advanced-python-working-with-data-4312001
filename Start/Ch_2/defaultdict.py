# Demonstrate the usage of defaultdict objects

from collections import defaultdict


# define a list of items that we want to count
fruits = ['apple', 'pear', 'orange', 'banana',
          'apple', 'grape', 'banana', 'banana']

# TODO: use a dictionary to count each element
fruitCounter = dict()
fruitCounter2 = defaultdict(int)
fruitCounter3 = defaultdict(lambda: 100)

# TODO: Count the elements in the list
# for fruit in fruits:
#     fruitCounter[fruit] += 1 da error porque existe frutas repetidas
for fruit in fruits:
    if fruit in fruitCounter:
        fruitCounter[fruit] += 1
    else:
        fruitCounter[fruit] = 1
print("Fruitcounter: ",fruitCounter)

for fruit in fruits:
    fruitCounter2[fruit] += 1

print("Fruitcounter2: ",fruitCounter2)

for fruit in fruits:
    fruitCounter3[fruit] += 1

print("Fruitcounter3: ",fruitCounter3)

