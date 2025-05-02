from datetime import timedelta

import jwt
from django.conf import settings
from django.contrib.auth import get_user_model
from django.utils import timezone

from fmgeadda_log.log import Log

logger = Log.get_default_logger()
User = get_user_model()


class JWTHelper:
    @classmethod
    def create_jwt(cls, user):
        """create JWT token.

        Args:
            user (_User_): user.
            device_id (_str_): device id needed to attach in token.

        Returns:
            dict : dict with key token
        """
        # Create the JWT payload
        data = {}
        current_time = timezone.now()
        payload = {
            "exp": int(
                (
                    current_time
                    + timedelta(days=int(settings.SIMPLE_JWT["TOKEN_LIFETIME"]))
                ).timestamp()
            ),
            "iat": current_time.timestamp(),
            "phone_number": str(user.phone_number),
        }
        data["token"] = jwt.encode(
            payload, settings.SIMPLE_JWT["SIGNING_KEY"], algorithm="HS256"
        )

        return data

    # @classmethod
    # def blacklist_user_token(cls, user):
    #     pass
