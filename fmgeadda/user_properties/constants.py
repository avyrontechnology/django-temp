from enum import Enum


class UserPropertyEnum(Enum):
    TOKEN = "token"

    @classmethod
    def get_values_list(cls):
        return list(map(lambda x: x.value, cls._member_map_.values()))

    @classmethod
    def get_keys_list(cls):
        return list(map(lambda x: x.name, cls._member_map_.values()))


USER_PROPERTIESVIEW_HTTP_METHODS = ("get", "list")
USER_PROPERTIES_FILTERS = ("user", "key", "value")

GET_USER_PROPERTY_KEYS = ()

INVALID_KEY = "Invalid key value"
