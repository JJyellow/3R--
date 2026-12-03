"""Example module for the demo package"""

from .logger_config import logger


def hello_world(message):
    """Example function to say Hello world with a message"""
    logger.debug("This is DEBUG level log message")
    logger.info("This is INFO level log message")
    logger.warning("This is WARN level log message")
    logger.error("This is ERROR level log message")
    return f"Hello world!: {message}"


def repeat_three_times(value: str) -> str:
    """將輸入值去除前後空白後重複三次。"""
    if not value or not value.strip():
        raise ValueError("value cannot be empty")
    cleaned = value.strip()
    return "\n".join([cleaned] * 3)
