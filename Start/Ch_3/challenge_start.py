# Example file for Advanced Python: Working With Data by Joe Marini
# Programming challenge: use advanced data collections on the earthquake data

import json
import csv
import datetime
 

# open the data file and load the JSON
with open("30DayQuakes.json", "r") as datafile:
    data = json.load(datafile)

# Create a CSV file with the following information:
# 40 most significant seismic events, ordered by most recent
# Header row: Magnitude, Place, Felt Reports, Date, and Google Map link
# Date should be in the format of YYYY-MM-DD

header = ["Magnitude", "Place", "Felt Reports", "Date", "Link"]
rows = []

def f(r):
    return r[3]

for quake in data["features"]:
    thedate = datetime.date.fromtimestamp(int(quake["properties"]["time"])/1000)
    coord = str("https://www.google.com/maps?q="+ str(quake["geometry"]["coordinates"][1]) + "," + str(quake["geometry"]["coordinates"][0])) 
    #GeoJson usa referencias longitud y latitud y maps usa latitud y longitud
    rows.append([quake["properties"]["mag"], quake["properties"]["place"], quake["properties"]["felt"], thedate, coord])

rows.sort(key=f)

with open("significantevents.csv", "w") as csvfile:
    writer = csv.writer(csvfile, delimiter=',')
    writer.writerow(header)
    writer.writerows(rows)
    