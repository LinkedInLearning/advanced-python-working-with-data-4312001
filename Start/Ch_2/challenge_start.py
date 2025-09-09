# Example file for Advanced Python: Working With Data by Joe Marini
# Programming challenge: use advanced data collections on the earthquake data

import json
from collections import Counter


# open the data file and load the JSON
with open("30DayQuakes.json", "r") as datafile:
    data = json.load(datafile)

lista = []
for event in data["features"]:
    lista.append(event["properties"]["type"])
dict = Counter(lista)
print(dict)
