"""
Constant messages are here.
"""

# medway_auth messages
API_LOGOUT_ALL_TTOKEN = "OK, goodbye, all refresh tokens blacklisted"
API_LOGOUT = ""
NO_PHONE_NUMBER = "Phone number not given"
NO_USER_WITH_GIVEN_PH_NO = "Account not found. Please sign up."
OTP_SENT = "OTP successfully send"
LOGIN_API_FAILED = "API failed"
OTP_OR_PHONE_MISSING = "Phone number, OTP and device_id not given"
OTP_VERIFICATION_FAILED = "OTP verification failed"

OTP_RESEND_REQUIRED_FIELD = "Required fields: send_whatsapp, send_sms"
OTP_RESEND_SUCCESS = "OTP sent again"
OTP_RESEND_FAILED = "OTP sent failed"
PHONE_NUMBER_LENGTH_ERROR = "Phone Number should be 10 digits Number"
USER_CREATION_FAILED = "User creation failed"
USER_DELETED_ERROR_MESSAGE = "User is already deleted"
WHATSAPP_PHONE_NUMBER_IS_PRIMARY_NUMBER = (
    "Your entered whatsapp number is same as your primary phone number."
)
NUMBER_IS_INVALID = "You have entered a already registered mobile number."
SUCCESS_RESPONSE = "success"
NO_USER_WITH_GIVEN_WHATSAPP_NUMBER = "User with given whatsapp_number not found"
WHATSAPP_OTP_SENT = "Otp successfully send on WhatsApp"


# userprofile messages
EDUCATION_UPDATE_FAILED = (
    "An error occurred while updating or creating the user profile education."
)
ENROLLMENT_UPDATE_FAILED = (
    "An error occurred while updating the user profile enrollment."
)
EDUCATION_DATA_UPDATE_FAILED = (
    "Error occurred while updating the user profile education data."
)
ENROLLMENT_DATA_UPDATE_FAILED = (
    "Error occurred while updating the user profile enrollment data."
)
EDUCATION_ENROLLMENT_UPDATE_FAILED = (
    "An error occurred while updating the user profile enrollment and education."
)
USER_ADDRESS_UPDATE_FAILED = "An error occurred while updating the User Address."
USER_PROFILE_UPDATION_FAILED = "An error occurred while updating the user profile."
COURSE_DOES_NOT_EXIST = "Invalid course value, Course does not exist."
PROFESSIONAL_DOES_NOT_EXIST = "Invalid professional value, Professional does not exist."
SOMETHING_WENT_WRONG = "something went wrong!!!"
PASS_FCM_TOKEN = "pass fcm_token"

# TOPIC UTILS
VIDEO_CALC_FAILED = "Error occurred while calculating video duration."
NOTE_PAGE_COUNT_CALC_FAILED = "Error occurred while calculating pages in note pdf."
