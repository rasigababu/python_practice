import logging

logging.basicConfig(level=logging.DEBUG)

logging.debug("Checking sales data")
logging.info("Sales report started")
logging.warning("Some sales records are missing")
logging.error("Unable to process a record")
logging.critical("Sales report failed")