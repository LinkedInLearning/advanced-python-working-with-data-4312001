# Demonstrate how to customize logging output

import logging

# TODO: add another function to log from
fmstr = "User: %(user)s %(asctime)s: %(levelname)s: %(funcName)s Line:%(lineno)d %(message)s"
datestr = "%m/%d/%Y %I:%M:%S %p"
exdata = {'user': 'joem@example.com'}
#Si el formato fmstr tiene "user", todos los logs tienen que añadir la función extra ya que necesita de esa informacion. 

def anotherFunction():
    logging.debug("This is a debug-level log message", extra=exdata)

# set the output file and debug level, and
# TODO: use a custom formatting specification
logging.basicConfig(filename="output2.log",
                    level=logging.DEBUG,
                    format=fmstr,
                    datefmt=datestr)

logging.info("This is an info-level log message", extra=exdata)
logging.warning("This is a warning-level message", extra=exdata)
anotherFunction()

#Así tengo un registro de a que hora se han ejecutado las funciones. Esto puede servir para recoger muhcos datos como cuando ocurren bugs, cuando se ejecutan funciones, etc