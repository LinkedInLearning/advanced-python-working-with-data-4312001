# Example file for Advanced Python: Working With Data by Joe Marini
# sorting data with the sorted() and sort() functions

import json


numbers = [42, 54, 19, 17, 23, 31, 16, 4]
names = ["Jeff", "Bill", "Addie", "Stephanie", "Zach", "Lukas", "Joe", "Stacy"]

# TODO: the sorted() function can be used to return a new list with sorted data
print(sorted(numbers))
print(sorted(numbers,reverse=True))
print(sorted(numbers, key=lambda x: x % 7,reverse=True)) #Ordenado de mas a menos(reverse=True) bajo el criterio de modulo 7

# TODO: alternately, you can use the list object's sort() method, which sorts the list in-place
numbers.sort() #Esta funcion no devuelve nada, solo modifica la lista.
print(numbers)
numbers.sort(reverse=True)
print(numbers)
numbers.sort(key=lambda x: x % 7 ,reverse=True)
print(numbers)

# TODO: To sort custom objects, we can tell the sort function which property to use
# by specifying a key function

# open the data file and load the JSON
with open("30DayQuakes.json", "r") as datafile:
    data = json.load(datafile)

def getmag(dataitem):
    magnitude = dataitem["properties"]["mag"]
    if (magnitude is None):
        magnitude = 0
    return float(magnitude)

data["features"].sort(key=getmag, reverse=True)
print(data["features"][0]) #Es igual que buscar el maximo ya que lo ordena de mayor a menor y busco el primero
print(data["features"][0]["properties"]["mag"], data["features"][0]["properties"]["place"])

for i in range(0, 10):
    print(data["features"][i]["properties"]["mag"], data["features"][i]["properties"]["place"])