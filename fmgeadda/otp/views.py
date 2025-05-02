from django.contrib.auth import get_user_model
from django.db.models import Q
from drf_yasg import openapi
from drf_yasg.utils import swagger_auto_schema
from rest_framework import generics, status
from rest_framework.permissions import AllowAny, IsAuthenticated

from auth_pro.authentication.helper import JWTHelper
from auth_pro.helper import AuthHelper
from constants import messages
from constants.loader.constant import AUTOMATION_USERS_LIST

# from notification.constants import INDIA_COUNRY_CODE
# from notification.tasks import parse_phone_number
from otp.otp_manager import OtpManager
from fmgeadda.response import APIResponse, ErrorAPIResponse
from fmgeadda_log.log import Log
from user_properties.constants import UserPropertyEnum
from user_properties.helper import UserPropertyHelper

logger = Log.get_default_logger()
User = get_user_model()


# Swagger fields
phone_number = openapi.Parameter(
    "phone_number", in_=openapi.IN_BODY, type=openapi.TYPE_STRING
)
whatsapp_number = openapi.Parameter(
    "whatsapp_number", in_=openapi.IN_BODY, type=openapi.TYPE_STRING
)
otp = openapi.Parameter("otp", in_=openapi.IN_BODY, type=openapi.TYPE_STRING)
send_whatsapp = openapi.Parameter(
    "send_whatsapp", in_=openapi.IN_BODY, type=openapi.TYPE_BOOLEAN
)
send_sms = openapi.Parameter("send_sms", in_=openapi.IN_BODY, type=openapi.TYPE_BOOLEAN)


class CreateOtpView(generics.CreateAPIView):
    permission_classes = (AllowAny,)

    @swagger_auto_schema(
        request_body=openapi.Schema(
            type=openapi.TYPE_OBJECT,
            properties={
                "phone_number": phone_number,
                "send_whatsapp": send_whatsapp,
            },
        )
    )
    def post(self, request, format=None):
        data = request.data
        phone_number = data.get("phone_number", None)
        send_whatsapp = data.get("send_whatsapp", False)
        # country_code, _ = parse_phone_number(phone_number)
        if not phone_number:
            logger.error(messages.NO_PHONE_NUMBER)
            return ErrorAPIResponse(
                message=messages.NO_PHONE_NUMBER,
                status=status.HTTP_404_NOT_FOUND,
            )

        user = User.objects.filter(phone_number=phone_number).first()
        if not user or user.is_deleted:
            logger.error(f"{messages.NO_USER_WITH_GIVEN_PH_NO} : {phone_number}")
            return ErrorAPIResponse(
                message=messages.NO_USER_WITH_GIVEN_PH_NO,
                status=status.HTTP_404_NOT_FOUND,
            )
        try:
            otp_manager = OtpManager(user_id=user.id, phone_number=phone_number)
            otp_manager.generate_otp()
            otp_manager.send_otp(send_whatsapp)

            logger.info(f"{messages.OTP_SENT} for User Id : {user.id}")
            # if country_code != INDIA_COUNRY_CODE:
            #     otp_message = messages.WHATSAPP_OTP_SENT
            # else:
            #     otp_message = messages.OTP_SENT
            return APIResponse(
                message=messages.OTP_SENT,
                status=status.HTTP_200_OK,
            )
        except Exception as ex:
            logger.error("Error while creating otp, Error: {}".format(str(ex)))
            if otp_manager.error:
                return ErrorAPIResponse(
                    message=otp_manager.error, status=status.HTTP_400_BAD_REQUEST
                )

        return ErrorAPIResponse(
            message=messages.LOGIN_API_FAILED,
            status=status.HTTP_500_INTERNAL_SERVER_ERROR,
        )


class OtpResendView(generics.CreateAPIView):
    permission_classes = (AllowAny,)

    @swagger_auto_schema(
        request_body=openapi.Schema(
            type=openapi.TYPE_OBJECT,
            properties={
                "phone_number": phone_number,
                "send_sms": send_sms,
                "send_whatsapp": send_whatsapp,
            },
        )
    )
    def post(self, request, format=None):
        data = request.data
        send_whatsapp = data.get("send_whatsapp", False)
        send_sms = data.get("send_sms", False)
        phone_number = data.get("phone_number", False)
        user = User.objects.filter(phone_number=phone_number).first()

        if not user or user.is_deleted:
            logger.error(f"No user found with the given phone number : {phone_number}")
            return ErrorAPIResponse(
                message=messages.NO_USER_WITH_GIVEN_PH_NO,
                status=status.HTTP_404_NOT_FOUND,
            )

        if not send_whatsapp and not send_sms:
            logger.error(
                f"Neither WhatsApp nor SMS selected for OTP resend, User ID : {user.id}"
            )
            return ErrorAPIResponse(
                message=messages.OTP_RESEND_REQUIRED_FIELD,
                status=status.HTTP_400_NOT_FOUND,
            )

        try:
            otp_manager = OtpManager(user_id=user.id, phone_number=phone_number)
            otp_manager.resend_otp(send_sms, send_whatsapp)
            logger.info("OTP resent successfully for User Id %s", user.id)
            return APIResponse(
                message=messages.OTP_RESEND_SUCCESS, status=status.HTTP_200_OK
            )
        except Exception as ex:
            logger.error("Error while resending otp, Error: {}".format(str(ex)))
            if otp_manager.error:
                return ErrorAPIResponse(
                    message=otp_manager.error, status=status.HTTP_400_BAD_REQUEST
                )

        return ErrorAPIResponse(
            message=messages.OTP_RESEND_FAILED, status=status.HTTP_400_BAD_REQUEST
        )


class OtpValidationView(generics.CreateAPIView):
    permission_classes = (AllowAny,)

    @swagger_auto_schema(
        request_body=openapi.Schema(
            type=openapi.TYPE_OBJECT,
            properties={
                "phone_number": phone_number,
                "otp": otp,
                # "device_id": device_id,
                # "device_name": openapi.Schema(
                #     type=openapi.TYPE_STRING, description="Device name of user"
                # ),
            },
        )
    )
    def post(self, request, format=None):
        data = request.data
        phone_number = data.get("phone_number", None)
        otp = data.get("otp", None)

        # Getting Automation Users List
        automation_users = AUTOMATION_USERS_LIST
        logger.debug("Automation Users list : %s" % automation_users)

        # Check for automation user in the List
        if phone_number in automation_users:
            user = User.objects.filter(phone_number=phone_number).first()
            logger.debug("Automation User : %s" % {user})
        else:
            # error for missing field
            missing_params = [
                field
                for field, value in [
                    ("phone_number", phone_number),
                    ("otp", otp),
                ]
                if not value
            ]
            if missing_params:
                error_message = f"{', '.join(missing_params)} not given"
                logger.error(f"field is missing, {error_message}.")
                return ErrorAPIResponse(
                    message=error_message,
                    status=status.HTTP_404_NOT_FOUND,
                )
            user = User.objects.filter(phone_number=phone_number).first()
            logger.debug("Common User : %s" % {user})

            if not user or user.is_deleted:
                return ErrorAPIResponse(
                    message=messages.NO_USER_WITH_GIVEN_PH_NO,
                    status=status.HTTP_404_NOT_FOUND,
                )

        try:
            data = {}
            # create token
            data["token"] = JWTHelper.create_jwt(user).get("token")

            otp_manager = OtpManager(user_id=user.id, phone_number=phone_number)

            # Check if users is in automation user list
            is_automation_user = phone_number in automation_users

            # verify otp if user is not in automated list
            if not is_automation_user:
                otp_manager.varify_otp(otp=otp)

            # perform pre=login activity
            AuthHelper.pre_login_activity(
                user,
                otp_manager,
                data.get("token"),
                is_automation_user,
            )
            return APIResponse(data=data, status=status.HTTP_200_OK)
        except Exception as ex:
            logger.error("Error while validating otp, Error: {}".format(str(ex)))
            if otp_manager.error:
                return ErrorAPIResponse(
                    message=otp_manager.error, status=status.HTTP_400_BAD_REQUEST
                )
            return ErrorAPIResponse(
                message=messages.OTP_VERIFICATION_FAILED,
                status=status.HTTP_400_BAD_REQUEST,
            )
