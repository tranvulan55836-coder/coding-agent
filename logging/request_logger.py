from logging.logger import (
    get_logger
)

logger = get_logger(
    "request"
)


def log_request(
    method,
    path
):

    logger.info(
        f"{method} {path}"
    )