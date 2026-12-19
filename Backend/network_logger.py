import logging

logging.basicConfig(
    filename="netpulse.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def log_network_event(message, level="info"):

    if level == "info":
        logging.info(message)

    elif level == "warning":
        logging.warning(message)

    elif level == "error":
        logging.error(message)

    elif level == "critical":
        logging.critical(message)

