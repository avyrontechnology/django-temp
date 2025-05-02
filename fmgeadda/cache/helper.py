from django.core.cache import cache
from utils.singleton import Singleton


class CacheHelper(metaclass=Singleton):
    """Cache helper class"""

    logger = None

    @classmethod
    def get_logger(cls):
        if not cls.logger:
            from fmgeadda_log.log import Log

            cls.logger = Log().get_default_logger()

    @classmethod
    def set_data(cls, key, value, time=None):
        """set key in cache.

        Args:
            key : key
            value : value
            time : time

        Returns:
            _type_: bool
        """
        if time:
            return cache.set(key, value, time)
        return cache.set(key, value)

    @classmethod
    def get_data(cls, key):
        """get cache key

        Args:
            key : key string.

        Returns:
            _type_: value
        """
        return cache.get(key)

    @classmethod
    def delete_data(cls, key):
        """Delete key from cache
        Args:
            key : key string.
        Returns:
            bool: True if the key is deleted successfully, else False
        """
        return cache.delete(key)

    @classmethod
    def delete_bulk_keys(cls, pattern):
        """Delete pattern based keys from cache
        Args:
            keys : keys string.
        """
        cls.get_logger()
        keys = cache.delete_many(keys=cache.keys(pattern))
        cls.logger.info(
            "Deleted {} keys for matching pattern: {}".format(keys, pattern)
        )
