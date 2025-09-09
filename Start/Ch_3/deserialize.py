# Example file for Advanced Python: Working With Data by Joe Marini
# read data from a CSV file into an object structure

import csv
import pprint


# read the contents of a CSV file into an object structure
result = []

# TODO: open the CSV file for reading

#1
with open("largequakes.csv", "r") as csvfile:
    result =list(csv.reader(csvfile))
pprint.pp(result)

#2
with open("largequakes.csv", "r") as csvfile:
    reader = csv.reader(csvfile)
    for row in reader:
        print(row)

#3
with open("largequakes.csv", "r") as csvfile: #Lo bueno de esto, es que puede leerse como un diccionario y acceder a los campos por su nombre.
    reader = csv.DictReader(csvfile)
    sniffer = csv.Sniffer()
    sample = csvfile.read(1024)
    csvfile.seek(0)
    if (sniffer.has_header(sample)): #Si el archivo tiene cabecera, lo salta
        next(reader)

    for row in reader:
        result.append(
            {
                "place": row["Place"],
                "magnitude": row["Magnitude"],
                "date": row["Date"],
                "link": row["Link"]
            }
        )
pprint.pp(result)