from loguru import logger
import sys


def init_logger() -> None:
    logger.remove()
    logger.add(
        sys.stdout,
        level="INFO",
        format="{time:YYYY-MM-DD HH:mm:ss} | {level} | {message}",
        backtrace=False,
        diagnose=False,
    )
    logger.info("Logger initialized for Worker Rights Agent backend")
