"""Write errors to a log with their details."""

import logging
import sys

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s", stream=sys.stdout)

logging.info("starting")
try:
    value = [1, 2, 3][10]
except IndexError:
    logging.exception("could not read the item")
logging.warning("finished with errors")
