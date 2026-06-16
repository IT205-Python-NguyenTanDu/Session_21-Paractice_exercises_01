import logging


def setup_logging():
    """Configure the root logger once for the whole application.

    All feature modules obtain a named logger via logging.getLogger(__name__).
    This function must be called exactly once, at application startup in main.py.
    """
    logging.basicConfig(
        filename="momo_transactions.log",
        level=logging.DEBUG,
        format="%(asctime)s - %(levelname)s - [%(name)s] - %(message)s",
        encoding="utf-8",
    )
