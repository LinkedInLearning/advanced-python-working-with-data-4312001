# Demonstrate the usage of Counter objects

from collections import Counter


# list of students in class 1
class1 = ["Bob", "James", "Chad", "Darcy", "Penny", "Hannah",
          "Kevin", "James", "Melanie", "Becky", "Steve", "Frank"]

# list of students in class 2
class2 = ["Bill", "Barry", "Cindy", "Debbie", "Frank",
          "Gabby", "Kelly", "James", "Joe", "Sam", "Tara", "Ziggy"]

# TODO: Create a Counter for class1 and class2
counter1 = Counter(class1)
counter2 = Counter(class2)
print(str(counter1) + "\n" + str(counter2))

# TODO: How many students in class 1 named James?
print("There are " + str(counter1["James"]) + " students named James in class 1") 

# TODO: How many students are in class 1?
print(sum(counter1.values()), "students in class 1")

# TODO: Combine the two classes
counter1.update(class2)
print(counter1)

# TODO: What's the most common name in the two classes?
print(f"El nombre mas repetido es {counter1.most_common(1)[0][1]} con {counter1.most_common(1)[0][1]} nombres") 
#Hay que hacer [0][0] porque most_common() devuelve una tupla, entonces hay que meterse en la tupla 0 y ver el valor 0 o 1 de esa tupla.

# TODO: Separate the classes again
counter1.subtract(class2)
print(counter1)

# TODO: What's common between the two classes? #La interseccion
print(counter1 & counter2)
 