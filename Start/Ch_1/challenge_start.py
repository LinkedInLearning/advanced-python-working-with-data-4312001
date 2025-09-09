# Example file for Advanced Python: Working With Data by Joe Marini
# Programming challenge: summarize the earthquake data

import json


# for this challenge, we're going to summarize the earthquake data as follows:
# 1: How many quakes are there in total?
# 2: How many quakes were felt by at least 100 people?
# 3: Print the name of the place whose quake was felt by the most people, with the # of reports
# 4: Print the top 10 most significant events, with the significance value of each

# open the data file and load the JSON
with open("30DayQuakes.json", "r") as datafile:
    data = json.load(datafile)

#1
TotalQuakes = sum(quake["properties"]["type"] == "earthquake" for quake in data["features"])   
print(f"Hay {TotalQuakes} terremotos en total.")

TotalEvents = len(data["features"]) 
print(f"Hay {TotalEvents} eventos en total.")

#2
TotalFelt = sum(quake["properties"]["felt"] is not None and quake["properties"]["type"] is not None and quake["properties"]["felt"] >= 100 and quake["properties"]["type"] == "earthquake" for quake in data["features"])   
print(f"Hay {TotalFelt} terremotos con mas de 100 muertes.")

#3
def f(q):
    if q["properties"]["felt"] is None:
        return 0
    else:
        return q["properties"]["felt"]

MostFeltEvent= max(data["features"], key=f)
print(f"El terremoto mas grande fue {MostFeltEvent['properties']['place']} con {MostFeltEvent['properties']['felt']} muertes.")
4#
def getmag(q):
    if q["properties"]["sig"] is None:
        return 0
    else:
        return q["properties"]["sig"]
    
queakesorted = sorted(data["features"], key=getmag, reverse=True)
counter = 0
for quake in queakesorted[0:10]:
    counter += 1
    print(f"El {counter} terremoto mas grande fue {quake['properties']['place']} con {quake['properties']['sig']} de significancia.")


