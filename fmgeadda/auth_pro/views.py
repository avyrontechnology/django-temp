from auth_pro import messages
from auth_pro.helper import AuthHelper
from auth_pro.serializers import RegisterSerializer
from constants import messages
from constants.messages import (
    API_LOGOUT,
    USER_CREATION_FAILED,
    USER_DELETED_ERROR_MESSAGE,
)
from django.contrib.auth import get_user_model
from django.utils import timezone
from otp.otp_manager import OtpManager
from rest_framework import generics, status
from rest_framework.exceptions import ValidationError
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.views import APIView
from fmgeadda_log.log import Log
from user_properties.constants import UserPropertyEnum
from user_properties.helper import UserPropertyHelper

from fmgeadda.response import APIResponse, ErrorAPIResponse

logger = Log.get_default_logger()
User = get_user_model()


class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    permission_classes = (AllowAny,)
    serializer_class = RegisterSerializer

    def post(self, request, *args, **kwargs):
        try:
            user = None
            data = request.data
            name = data.get("name")
            phone_number = data.get("phone_number")
            send_whatsapp = data.get("send_whatsapp", False)
            user_email = data.get("email")
            if not (name and phone_number):
                raise Exception("Required fields: name, device_id, phone_number")

            if User.objects.filter(email=user_email).exists():
                logger.error(
                    "User registration attempt with an already registered email. Phone number: {}, Email: {}".format(
                        phone_number, user_email
                    )
                )
                return ErrorAPIResponse(
                    message=messages.ENTERED_EMAIL_ALREADY_EXISTS,
                    status=status.HTTP_400_BAD_REQUEST,
                )

            user = User.objects.filter(
                phone_number__endswith=phone_number[-10:]
            ).first()
            if user and not user.is_phone_verified:
                logger.error(
                    "User already registered, please verify your phone number."
                )
                return ErrorAPIResponse(
                    message=messages.REGISTERED_USER_PHONE_NUMBER_NOT_VERIFIED,
                    status=status.HTTP_400_BAD_REQUEST,
                )
            if user and not user.is_deleted:
                logger.error("User already exists, Try login,User: {}".format(user))
                return ErrorAPIResponse(
                    message="User already exists, Try login",
                    status=status.HTTP_400_BAD_REQUEST,
                )

            serializer = RegisterSerializer(data=data)
            try:
                if serializer.is_valid(raise_exception=True):
                    user = serializer.create(serializer.data)

            except ValidationError as e:
                # Catch and format the errors dynamically
                # Extracting only the error message strings
                error_messages = {}
                for field, errors in serializer.errors.items():
                    error_messages[field] = [str(error) for error in errors]

                error_messages_only = next(
                    (error for errors in error_messages.values() for error in errors),
                    None,
                )

                logger.error(
                    "In register api new user entered wrong details:{}.".format(e)
                )
                return ErrorAPIResponse(
                    message=error_messages_only, status=status.HTTP_400_BAD_REQUEST
                )

            data = serializer.data

            # AuthHelper.post_register_activity(user, referred_by, device_id)

            if user:
                otp_manager = OtpManager(
                    user_id=user.id, phone_number=str(user.phone_number)
                )
                otp_manager.generate_otp()
                otp_manager.send_otp(send_whatsapp)
                data.update({"otp_sent": True})

            else:
                logger.error(USER_CREATION_FAILED)
                return ErrorAPIResponse(
                    message=USER_CREATION_FAILED,
                    status=status.HTTP_400_BAD_REQUEST,
                )
            data.update({"message": "Registration Successful"})
            logger.info("User Registration Successful User Id : %s ", user.id)

            return APIResponse(
                data=data,
                status=status.HTTP_201_CREATED,
            )

        except Exception as ex:
            logger.error(
                "Exception occured while creating user, Ex: {}".format(str(ex))
            )
            return ErrorAPIResponse(
                message=str(ex),
                status=status.HTTP_400_BAD_REQUEST,
            )


class APILogoutView(APIView):
    permission_classes = (IsAuthenticated,)

    def post(self, request, *args, **kwargs):
        user = request.user
        logger.info("User:{}, logout feature started.".format(user.id))
        UserPropertyHelper.delete_user_property(
            user=user, property=UserPropertyEnum.TOKEN
        )
        UserPropertyHelper.delete_user_property_cache(User, UserPropertyEnum.TOKEN)
        return APIResponse(message=API_LOGOUT, status=status.HTTP_200_OK)


class DeleteUserView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, *args, **kwargs):
        user = request.user
        data = request.data
        additional_info = data.get("additional_info")
        if not user.is_deleted:
            logger.debug("Processing deleted user {}".format(user))
            phone_number = user.phone_number
            email = user.email

            # Count the number of users with related phone number
            suffix = user.id
            modified_phone_number = "{}_{:02}".format(phone_number, suffix)
            modified_email = "{}_{:02}".format(email, suffix) if email else None

            # Updating the user phone number and referral code
            logger.debug(
                "Updating the user's existing phone number {}, to {} and existing email code {} to {}".format(
                    user.phone_number,
                    modified_phone_number,
                    user.email,
                    modified_email,
                )
            )

            if additional_info:
                user.additional_info.update(additional_info)
            user.phone_number = modified_phone_number
            user.email = modified_email
            user.is_deleted = True
            user.is_active = False
            user.deleted_at = timezone.now()
            user.deleted_by = request.user
            user.save()
            logger.info(
                "Successfully modified the deleted user ID {} and mobile number: {}".format(
                    user.id, user.phone_number
                )
            )

            return APIResponse(
                message="User has been deleted",
                status=status.HTTP_200_OK,
            )
        else:
            logger.info(USER_DELETED_ERROR_MESSAGE)
            return APIResponse(
                message=USER_DELETED_ERROR_MESSAGE,
                status=status.HTTP_400_BAD_REQUEST,
            )
