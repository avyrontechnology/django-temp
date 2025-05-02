import jwt
from django.conf import settings
from django.contrib.auth import get_user_model
from rest_framework import authentication
from rest_framework.exceptions import AuthenticationFailed, ParseError

from fmgeadda_log.log import Log
from user_properties.constants import UserPropertyEnum
from user_properties.helper import UserPropertyHelper

logger = Log.get_default_logger()
User = get_user_model()


class JWTAuthentication(authentication.BaseAuthentication):
    def authenticate(self, request):
        # Extract the JWT from the Authorization header
        jwt_token = request.META.get("HTTP_AUTHORIZATION")
        if jwt_token is None:
            return None

        # header_device_id = request.headers.get("DEVICE_ID")
        # if header_device_id is None:
        #     return None

        jwt_token = JWTAuthentication.get_the_token_from_header(
            jwt_token
        )  # clean the token
        # Decode the JWT and verify its signature
        try:
            payload = jwt.decode(
                jwt_token, settings.SIMPLE_JWT["SIGNING_KEY"], algorithms=["HS256"]
            )
        except jwt.exceptions.InvalidSignatureError:
            logger.error("jwt.exceptions.InvalidSignatureError: Invalid signature")
            raise AuthenticationFailed("Invalid signature")
        except Exception as ex:
            logger.error("JWTAuthentication Exception: {}".format(str(ex)))
            raise ParseError()

        # Get the user from the database
        phone_number = payload.get("phone_number")
        if phone_number is None:
            raise AuthenticationFailed("User identifier not found in JWT")

        user = User.objects.filter(phone_number=phone_number, is_active=True).first()
        if user is None:
            raise AuthenticationFailed("User not found")

        # check in property for user token
        u_prop_token = UserPropertyHelper.get_user_property(
            user=user, property=UserPropertyEnum.TOKEN
        )

        if not u_prop_token:
            raise AuthenticationFailed("Token not active")

        if u_prop_token.value != jwt_token:
            raise AuthenticationFailed("Token not active")

        # device id check
        # device_id = payload.get("device_id")
        # if not (str(device_id) == user.device_id == header_device_id):
        #     raise AuthenticationFailed("Not same device.")

        # Return the user and token payload
        return user, payload

    def authenticate_header(self, request):
        return "Bearer"

    @classmethod
    def get_the_token_from_header(cls, token):
        token = token.replace("Bearer", "").replace(" ", "")  # clean the token
        return token
