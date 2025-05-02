from django.contrib.auth import get_user_model
from django.utils import timezone

from fmgeadda_log.log import Log
from user_properties.constants import UserPropertyEnum
from user_properties.helper import UserPropertyHelper

logger = Log.get_default_logger()
User = get_user_model()


class AuthHelper:
    """Auth Helper"""

    @classmethod
    def pre_login_activity(
        cls,
        user,
        otp_manager,
        token,
        is_automation_user=False,
    ) -> None:
        logger.info("starting pre login activity for user, user_id: {}".format(user.id))
        try:
            # adding otp is_used True
            # skipping otp for automation user
            if not is_automation_user:
                otp_manager.otp.is_used = True
                otp_manager.otp.save()

            # update user info
            user.last_login = timezone.now()
            update_fields = [
                "last_login",
            ]

            if not user.is_phone_verified:
                user.is_phone_verified = True
                update_fields.append("is_phone_verified")
            user.save(update_fields)
            # set token in user property
            UserPropertyHelper.set_user_property(
                user=user, property=UserPropertyEnum.TOKEN, value=token
            )
        except Exception as ex:
            logger.error(f"Error occured in prelogin activity, Ex: {str(ex)}")

        logger.info(
            "pre login activity completed for user, user_id: {}".format(user.id)
        )
