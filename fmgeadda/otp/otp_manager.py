import base64
import os
from datetime import timedelta, timezone

import pyotp
from django.utils import timezone

# from notification.tasks import send_async_otp
# from notification.twilio import TwilioNotification
from otp import messages
from otp.models import Otp
from fmgeadda.exception import OtpManagerException
from fmgeadda_log.log import Log

logger = Log.get_default_logger()


class OtpManager:
    def __init__(self, user_id, phone_number=None, email=None) -> None:
        self.user_id = user_id
        self.phone_number = phone_number
        self.email = email
        self.otp = None
        self.existing_otp = None
        self.error = None
        self.send_sms = False  # use flag to send sms
        self.send_whatsapp = False  # use flag to send whatsapp
        self.send_email = False  # use flag to send email

    def _raise_exception(self) -> None:
        raise OtpManagerException(self.error)

    def _generate_otp(self) -> None:
        totp = pyotp.TOTP(base64.b32encode(os.urandom(16)).decode("utf-8"))
        self.otp = totp.now()

    def _update_existing_otp(self) -> None:
        if not self.existing_otp:
            logger.error(f"No existing otp to update, user_id: {self.user_id}")
            self.error = messages.NO_EXISTING_OTP_ERROR
            self._raise_exception()
        self._generate_otp()
        self.existing_otp.otp = self.otp
        self.existing_otp.created_at = timezone.now()
        self.existing_otp.is_used = False
        self.existing_otp.save()
        logger.debug("Existing otp saved")

    def _check_if_otp_exist(self) -> None:
        # check if combined otp exists
        if self.phone_number and self.email:
            self.existing_otp = Otp.objects.filter(
                phone=self.phone_number, email=self.email
            ).first()

        # check if phone otp exists
        elif self.phone_number:
            self.existing_otp = Otp.objects.filter(phone=self.phone_number).first()

        # check if email otp exists
        elif self.email:
            self.existing_otp = Otp.objects.filter(email=self.email).first()

    def _perform_otp_create(self) -> bool:
        # check if otp exists
        self._check_if_otp_exist()

        # if not existing otp create new otp
        if not self.existing_otp:
            self._generate_otp()
            self.save_otp()
            return True

        # if otp exists and valid raise error
        if not self.existing_otp.is_used and self.existing_otp.is_valid:
            self.otp = self.existing_otp
            return

        # update existing otp
        self._update_existing_otp()

    def save_otp(self) -> None:
        Otp.objects.create(
            phone=self.phone_number,
            otp=self.otp,
            email=self.email,
            user_id=self.user_id,
        )
        logger.debug(
            f"OTP created for phone_number: {self.phone_number}, otp: {self.otp}"
        )

    def get_otp_message(self) -> str:
        return f"Account Verification!\nYour OTP for Medway is {self.otp}.\nIt expires in 10 minutes"

    def _clean_otp(self) -> None:
        if isinstance(self.otp, Otp):
            self.otp = self.otp.otp

    def send_otp_to_user(self, send_sms=True, send_whatsapp=True) -> None:
        try:
            self._clean_otp()
            # msg = self.get_otp_message()
            # send_async_otp.apply_async(
            #     args=[
            #         self.phone_number,
            #         msg,
            #         self.otp,
            #         send_sms,
            #         send_whatsapp,
            #         self.user_id,
            #     ],
            #     retries=3,
            # )
        except Exception as ex:
            logger.exception(
                "Error while sending otp!!!! phone_number: %s , Error: %s"
                % (self.phone_number, str(ex))
            )
            self.error = messages.TOCOM_ERROR
            self._raise_exception()

    def generate_otp(self) -> None:
        self._perform_otp_create()

    def send_otp(self, send_whatsapp=False) -> None:
        send_sms = True
        self.send_otp_to_user(send_sms, send_whatsapp)

    def whatsapp_send_otp(self) -> None:
        self.send_otp_to_user(send_sms=False)

    def varify_otp(self, otp) -> None:
        valid_time = timezone.now() - timedelta(minutes=10)
        self.otp = Otp.objects.filter(
            phone=self.phone_number, otp=otp, created_at__gt=valid_time
        ).first()
        if not self.otp:
            logger.error(f"OTP not found for phone_number: {self.phone_number}")
            self.error = messages.INVALID_EXPIRED_OTP_ERROR
            self._raise_exception()
        if self.otp.is_used:
            logger.error(f"OTP already used for phone_number: {self.phone_number}")
            self.error = messages.OTP_USED_ERROR
            self._raise_exception()

    def resend_otp(self, send_sms, send_whatsapp) -> None:
        self._check_if_otp_exist()
        if not self.existing_otp:
            logger.error(f"No OTP to resend for user_id: {self.user_id}")
            self.error = messages.NO_OTP_TO_RESEND_ERROR
            self._raise_exception()
        if not self.existing_otp.is_valid:
            logger.error(f"OTP expired for user_id: {self.user_id}")
            self.error = messages.EXPIRED_OTP_ERROR
            self._raise_exception()
        if self.existing_otp.is_used:
            logger.error(f"OTP is used for phone_number of user_id: {self.user_id}")
            self.error = messages.OTP_ALREADY_USED_ERROR
            self._raise_exception()
        self.otp = self.existing_otp.otp
        self.send_otp_to_user(send_sms, send_whatsapp)
