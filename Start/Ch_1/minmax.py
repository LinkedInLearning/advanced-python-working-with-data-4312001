# Example file for Advanced Python: Working With Data by Joe Marini
# Demonstrates the usage of the min and max functions
import json


# Declare an array with some sample data in it
values = [3.0, 2.5, 5.1, 4.1, 1.8, 1.6, 2.2, 5.7, 6.1]
strings = ["one", "three", "five", "seven", "eleven", "eighteen"]


# TODO: The min() function finds the minimum value
print(min(values))
print(min(strings)) #Si no le pones key te da el que empieza por la letra mas "pequeña" que es la que antes este en el abecedario
print(min(strings, key = len)) #Key crea el criterio

# TODO: The max() function finds the maximum value
print(max(values))
print(max(strings)) 
print(max(strings, key = len))

# TODO: open the data file and load the JSON
with open("30DayQuakes.json", "r") as datafile:
    data = json.load(datafile)

def getmag(feature):
    magnitude = feature["properties"]["mag"]
    if (magnitude is None):
        magnitude = 0
    return float(magnitude)

print(max(data["features"], key=getmag)) #Si solo pongo esto, me da toda la informacion del quake bajo el criterio getmag
print((min(data["features"], key=getmag))["properties"]["mag"]) #En este, cojo toda la info del menor quake, 
                                                                #y seleccino el dato que quiero
