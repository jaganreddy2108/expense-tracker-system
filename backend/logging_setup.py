import logging

def setup_logger(logger_name):
    logger = logging.getLogger(logger_name)
    if logger.hasHandlers():
        return logger  # Logger already has handlers, return it as is
    logger.setLevel(logging.INFO)
    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    file_handler = logging.FileHandler("server.log")
    file_handler.setFormatter(formatter)

    logger.addHandler(file_handler)

    return logger