# demonstrate the logging api in Python
import logging

# TODO: Use basicConfig to configure logging
logging.basicConfig(level=logging.DEBUG, filemode="w", filename="output.log") #Esto hace que se escriban los mensajes en el fichero

# TODO: Try out each of the log levels
logging.debug("This is a debug-level log message")
logging.info("This is an info-level log message")
logging.warning("This is a warning-level message")
logging.error("This is an error-level message")
logging.critical("This is a critical-level message")

# TODO: Output formatted strings to the log
x = "string"
y = 10
logging.info(f"Here's a {x} variable and an int: {y}") 
