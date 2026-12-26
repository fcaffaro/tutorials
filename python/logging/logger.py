import logging

def add(x, y):
    logger.info("received data")
    logger.info("computing sum")
    res = x + y

    logger.info(f"returning res {res}")
    return res


if __name__ == '__main__':

    # the configuration must be set up before the first message is logged
    logging.basicConfig(
        level=logging.DEBUG,

        # the format can use the following keys:
        # - args a tuple of the arguments used to call the method
        # - asctime
        # - filename the name of the source file that logs the message
        # - module
        # - funcName
        # - levelName
        # - message
        format="[%(levelname)s] %(asctime)s %(module)s %(filename)s %(funcName)s %(args)s: %(message)s",
        datefmt="%Y-%m-%d %I:%M:%S %p"
    )


    logger = logging.getLogger(__name__)

    # log levels
    #  0 NOTSET: the level is inherited from the parent logger
    # 10 DEBUG: to provide detailed information, typically adopted to diagnose a bug or issue within an application
    # 20 INFO: to provide information that can be used to confirm that the application is working as expected
    # 30 WARNING: to provide infor on an unexpected event or an indication of some likely problem to investigate further
    # 40 ERROR: to rpvoide info on some serious issue or problem that the application has not been able to deal with
    # 50 CRITICAL: highest level of issue and is reserved for critical situations such as ones in which th e program can no longer continue executing

    logger.debug("This is a test")
    logger.error("The default log level is warning")

    try:
        x = 1/0
        print(x)
    except:
        logger.exception("Fault")

    add(10, 20)