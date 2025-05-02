from constants.models import Constant

constant_dict = {}
try:
    constant_list = Constant.objects.values("key_name", "key_value")
    for constant in constant_list:
        constant_dict[constant["key_name"]] = constant["key_value"]
except Exception as ex:
    print("Exception occured while loading constant_list", str(ex))

# After adding the constants below make sure to add it in "key_name_list" also in constants/management/commands/refresh_constants, and then run command "python manage.py refresh_constants" in terminal.
# Automation users list constant
AUTOMATION_USERS_LIST = constant_dict.get("AUTOMATION_USERS_LIST", [])

# Admin Emials constant
ADMIN_NOTIFICATION_EMAILS = constant_dict.get("ADMIN_NOTIFICATION_EMAILS", [])

ADMIN_EMAIL = constant_dict.get("ADMIN_EMAIL", [])
