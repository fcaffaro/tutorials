import logging
import logging.config
import yaml

def main():
    with open('logging.conf.yaml', 'r') as conf_file:
        config = yaml.safe_load(conf_file.read())
        logging.config.dictConfig(config)

    logger = logging.getLogger('myLogger')


    logger.debug("debug message")
    logger.info("debug info")
    logger.warning("debug warning")
    logger.error("debug error")


if __name__ == '__main__':
    main()