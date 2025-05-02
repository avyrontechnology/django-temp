from functools import wraps

from django.core.cache import cache
from fmgeadda_log.log import Log

logger = Log.get_default_logger()


def cache_function(timeout=60 * 15):
    """
    Decorator to cache the output of a function using Django's cache framework.

    :param timeout: Cache timeout in seconds (default: 15 minutes).
    """

    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            # Generate a unique cache key based on function name and arguments
            cache_key = f"{func.__name__}_{args}_{kwargs}"
            cached_result = cache.get(cache_key)

            if cached_result is None:
                logger.info("Cache miss: {}".format(cache_key))
                # Execute the function if result is not cached
                cached_result = func(*args, **kwargs)
                cache.set(cache_key, cached_result, timeout)
                return cached_result
            logger.info("Returning Cached function o/p: {}".format(cache_key))
            return cached_result

        return wrapper

    return decorator
