import logging
from django.conf import settings


class Log:
    """
    Log related code is here.
    """

    logger_name = settings.LOGGER_NAME

    @classmethod
    def get_default_logger(cls) -> logging.Logger:
        """
        Return the deafult logger ex-portal
        """
        try:
            return logging.getLogger(cls.logger_name)
        except Exception as ex:
            print(str(ex))
