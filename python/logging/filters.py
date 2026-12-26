import logging
from logging import LogRecord


class MyFilter(logging.Filter):

    def filter(self, record: LogRecord) -> bool:
        ''' The method receive as input the record of the log and must validate it returning a bool value'''

        # getMessage() returns the final text; record.msg is the text before its arguments are inserted
        if 'test' in record.getMessage():
            return False
        else:
            return True


if __name__ == '__main__':
    logging.basicConfig(format="%(asctime)s - %(message)s", level=logging.DEBUG)
    logger = logging.getLogger(__name__)

    logger.addFilter(MyFilter())

    logger.debug("This is a test")
    logger.info("This is real")

