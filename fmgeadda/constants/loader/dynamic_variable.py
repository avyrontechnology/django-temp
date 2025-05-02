from constants.models import DynamicVariable

dynamic_var_dict = {}
try:
    dynamic_var_list = DynamicVariable.objects.values("key_name", "key_value")
    for dynamic_variable in dynamic_var_list:
        dynamic_var_dict[dynamic_variable["key_name"]] = dynamic_variable["key_value"]
except Exception as ex:
    print("Exception occured while loading dynamic_var_list", str(ex))


# After adding the dynamic variables below make sure to add it in "key_name_list" also in constants/management/commands/refresh_constants, and then run command "python manage.py refresh_constants" in terminal.
# USER_PROFILE_PLAN_DISCOUNT = dynamic_var_dict.get("USER_PROFILE_PLAN_DISCOUNT") for reference
