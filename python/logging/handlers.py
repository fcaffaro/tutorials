"""https://docs.python.org/3/library/logging.handlers.html#module-logging.handlers"""

# StreamHandler default handler, sends logs to outputs such as stdout, stderr
# FileHandler sends to file
# RotatingFileHandler rotates the log file based on a maximum file size
# TimeRotatingFileHandler rotates the log file based on a specified time interval
# SocketHandler sends messages to a TCP/IP socket where it can be received by a TCP server
# SMTPHandler sends messages by the SMTP to an email server
# SysLogHandler sends log messages to a Unix syslog program
# HTTPHandler sends log message to HTTP server

import logging


# By default, file handler is set on the root logger
logging.basicConfig(handlers=[logging.NullHandler()])

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

# create a file handler which logs to the specified file
file_handler = logging.FileHandler(filename='example.log')
formatter = logging.Formatter('%(asctime)s - [%(levelname)s] %(name)s.%(funcName)s: %(message)s')
file_handler.setFormatter(formatter)
logger.addHandler(file_handler)



if __name__ == '__main__':
    logger.info('asdsad')

