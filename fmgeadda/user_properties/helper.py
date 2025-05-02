from typing import List

from cache.helper import CacheHelper
from django.contrib.auth import get_user_model
from fmgeadda_log.log import Log
from user_properties.constants import UserPropertyEnum
from user_properties.models import UserProperty

logger = Log.get_default_logger()
User = get_user_model()


class UserPropertyHelper:
    """User properties helper.

    This class provides utility methods for managing user properties,
    including setting, getting, deleting, and caching user properties.
    """

    INVALID_PROPERTY_KEY_ERROR = "property key is invalid"
    CACHE_TIMEOUT = 30 * 24 * 60 * 60

    @classmethod
    def _validate_property(cls, property) -> None:
        """Validate if the given property is a valid UserPropertyEnum.

        Args:
            property: The property to validate.

        Raises:
            Exception: If the property is not a valid UserPropertyEnum.
        """
        if not isinstance(property, UserPropertyEnum):
            logger.error(cls.INVALID_PROPERTY_KEY_ERROR)
            raise Exception(cls.INVALID_PROPERTY_KEY_ERROR)

    @classmethod
    def set_user_property(
        cls, user: User, property: UserPropertyEnum, value: str
    ) -> bool:
        """Set or update a user property.

        Args:
            user: The user object.
            property: The property to set or update.
            value: The value to assign to the property.

        Returns:
            bool: True if the property was set successfully, False otherwise.
        """
        try:
            cls._validate_property(property)
            # check if property exists then update
            u_prop = user.properties.filter(
                key=property.value
            ).first()  # property.value because property is Enum
            user_id = user.id
            if u_prop:
                u_prop.value = value
                u_prop.is_active = True
                u_prop.save()
                # cls.delete_user_property_cache(user, property)
                logger.info(
                    "Updated user property {} for user: {}".format(
                        property.value, user_id
                    )
                )
            else:
                # if property doesn't exist create new
                u_prop_data = {
                    "user_id": user_id,
                    "key": property.value,
                    "value": value,
                    "created_by_id": user_id,
                    "updated_by_id": user_id,
                }
                UserProperty.objects.create(**u_prop_data)
                logger.info(
                    "Created new user property {} for user: {}".format(
                        property.value, user_id
                    )
                )

            cache_key = f"user_{user_id}_property_{property.value}"
            user_property = user.properties.filter(
                key=property.value, is_active=True
            ).first()
            CacheHelper.set_data(cache_key, user_property, cls.CACHE_TIMEOUT)
            logger.info(
                "Cached user property {} for user: {}".format(property.value, user_id)
            )

            return True
        except Exception as e:
            logger.error("Error setting user property: {}".format(e))
            return False

    @classmethod
    def get_user_property(
        cls, user: User, property: UserPropertyEnum
    ) -> UserProperty | None:
        """Get a user property.

        Args:
            user: The user object.
            property: The property to retrieve.

        Returns:
            UserProperty | None: The user property object if found, otherwise None.
        """
        try:
            cls._validate_property(property)

            cache_key = f"user_{user.id}_property_{property.value}"
            cached_value = CacheHelper.get_data(cache_key)
            if cached_value is not None:
                logger.info(
                    "Returned Cached user property {} for user: {}".format(
                        property.value, user.id
                    )
                )
                return cached_value

            user_property = user.properties.filter(
                key=property.value, is_active=True
            ).first()

            if user_property:
                CacheHelper.set_data(cache_key, user_property, cls.CACHE_TIMEOUT)
                logger.info(
                    "Cached user property {} for user: {}".format(
                        property.value, user.id
                    )
                )

            return user_property
        except Exception as e:
            logger.error("Error getting user property: {}".format(e))
            return None

    @classmethod
    def delete_user_property(cls, user: User, property: UserPropertyEnum) -> bool:
        """Delete a user property.

        Args:
            user: The user object.
            property: The property to delete.

        Returns:
            bool: True if the property was deleted successfully, False otherwise.
        """
        cls._validate_property(property)
        return user.properties.filter(key=property.value).update(is_active=False)

    @classmethod
    def user_property_exists(cls, user: User, property: UserPropertyEnum) -> bool:
        """Check if a user property exists and is active.

        Args:
            user: The user object.
            property: The property to check.

        Returns:
            bool: True if the property exists and is active, False otherwise.
        """
        cls._validate_property(property)
        return user.properties.filter(key=property.value, is_active=True).exists()

    @classmethod
    def bulk_delete_user_properties(
        cls, user: User, property_keys: List[UserPropertyEnum]
    ) -> bool:
        """Bulk delete user properties.

        Args:
            user: The user object.
            property_keys: A list of properties to delete.

        Returns:
            bool: True if the properties were deleted successfully, False otherwise.
        """
        for property_key in property_keys:
            cls.delete_user_property(user, property_key)
        logger.info(f"Bulk deleted user properties for user: {user.id}")
        return True

    @classmethod
    def delete_user_property_cache(cls, user: User, property: UserPropertyEnum) -> bool:
        """Delete a user property from the cache.

        Args:
            user: The user object.
            property: The property to delete from the cache.

        Returns:
            bool: True if the property was deleted from the cache successfully, False otherwise.
        """
        try:
            cls._validate_property(property)
            cache_key = f"user_{user.id}_property_{property.value}"
            CacheHelper.delete_data(cache_key)
            logger.info(
                "Deleted cached user property {} for user: {}".format(
                    property.value, user.id
                )
            )
            return True
        except Exception as e:
            logger.error(
                "Error deleting user property cache for user_id:{}, {}".format(
                    user.id, e
                )
            )
            return False
