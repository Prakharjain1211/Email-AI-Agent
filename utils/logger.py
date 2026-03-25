# utils/logger.py

import logging  # Built-in Python module for logging messages

def get_logger(name: str) -> logging.Logger:
    """
    Creates and returns a configured logger instance.

    Args:
        name (str): Name of the logger (usually __name__ of the file/module)

    Returns:
        logging.Logger: Configured logger object
    """

    # Get a logger with the given name
    # If it already exists, Python returns the same instance (singleton-like behavior)
    logger = logging.getLogger(name)

    # Check if handlers are already attached
    # This prevents adding multiple handlers when function is called multiple times
    if not logger.handlers:

        # Set logging level to DEBUG (captures all levels: DEBUG, INFO, WARNING, ERROR, CRITICAL)
        logger.setLevel(logging.DEBUG)

        # Create a handler that outputs logs to the console (stdout)
        handler = logging.StreamHandler()

        # Define log message format
        # Example output:
        # 2026-03-25 10:30:00,123 - my_module - INFO - This is a log message
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )

        # Attach formatter to handler
        handler.setFormatter(formatter)

        # Attach handler to logger
        logger.addHandler(handler)

    # Return the configured logger
    return logger
