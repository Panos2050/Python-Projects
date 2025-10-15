import logging

# Create a logger
logger = logging.getLogger("my_logger")
logger.setLevel(logging.DEBUG)  # Capture everything (DEBUG and above)

# === File Handler ===
file_handler = logging.FileHandler("app.log")
file_handler.setLevel(logging.DEBUG)  # Log everything to the file
file_format = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
file_handler.setFormatter(file_format)

# === Console Handler ===
console_handler = logging.StreamHandler()
console_handler.setLevel(logging.ERROR)  # Only show ERROR+ on terminal
console_format = logging.Formatter('%(levelname)s: %(message)s')
console_handler.setFormatter(console_format)

# === Add handlers to the logger ===
logger.addHandler(file_handler)
logger.addHandler(console_handler)

# === Example Log Messages ===
logger.debug("Debug: useful for developers")
logger.info("Info: the app is starting")
logger.warning("Warning: disk space low")
logger.error("Error: something failed!")
logger.critical("Critical: system is crashing!")
import logging

# Create a logger
logger = logging.getLogger("my_logger")
logger.setLevel(logging.DEBUG)  # Capture everything (DEBUG and above)

# === File Handler ===
file_handler = logging.FileHandler("app.log")
file_handler.setLevel(logging.DEBUG)  # Log everything to the file
file_format = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
file_handler.setFormatter(file_format)

# === Console Handler ===
console_handler = logging.StreamHandler()
console_handler.setLevel(logging.ERROR)  # Only show ERROR+ on terminal
console_format = logging.Formatter('%(levelname)s: %(message)s')
console_handler.setFormatter(console_format)

# === Add handlers to the logger ===
logger.addHandler(file_handler)
logger.addHandler(console_handler)

# === Example Log Messages ===
logger.debug("Debug: useful for developers")
logger.info("Info: the app is starting")
logger.warning("Warning: disk space low")
logger.error("Error: something failed!")
logger.critical("Critical: system is crashing!")
