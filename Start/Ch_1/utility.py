# Example file for Advanced Python: Working With Data by Joe Marini
# demonstrates the use of the any, all, and sum functions
import json

values = [0, 1, 2, 3, 4, 5]

# TODO: any() can be used to see if any value in a sequence is True
print("Existe algun valor igual a 1? ", any(x == 1 for x in values))
print("Existe algun valor menor que 0? ", any(x < 0 for x in values))

# TODO: all() will detect if all of the values in a sequence are True
print("Todos los valores son menores que 5? ", all(x <= 5 for x in values))
print("Todos los valores son menores que 2? ", all(x < 2 for x in values))

# TODO: sum() can be use to add all of the values in a sequence
print(sum(values))

# these utility functions don't have callbacks like min or max,
# but we can use a generator for more fine control

# open the data file and load the JSON
with open("30DayQuakes.json", "r") as datafile:
    data = json.load(datafile)

# TODO: are there any quake reports that were felt by more than 25,000 people?
print(any(quake["properties"]["felt"] is not None and quake["properties"]["felt"] > 25000 for quake in data["features"]))
#Para cada terremoto de los datos (data["features"]) va comprobando el numero

# TODO: how many quakes were felt by more than 500 people?
counter=0
for quake in data["features"]:
    if quake["properties"]["felt"] is not None and quake["properties"]["felt"] >= 500:
        counter += 1
print(counter)

print(sum(quake["properties"]["felt"] is not None and quake["properties"]["felt"] >= 500 for quake in data["features"]))

# TODO: how many quakes had a magnitude of 6 or larger?
counter2=0
for quake in data["features"]:
    if quake["properties"]["mag"] is not None and quake["properties"]["mag"] >= 6:
        counter2 += 1
print(counter2)

print(sum(quake["properties"]["mag"] is not None and quake["properties"]["mag"] >= 6 for quake in data["features"]))