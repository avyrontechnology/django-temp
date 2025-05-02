from django.urls import path

from . import views

urlpatterns = [
    path("otp/create-otp/", views.CreateOtpView.as_view(), name="create-otp"),
    path("otp/resend-otp/", views.OtpResendView.as_view(), name="resend-otp"),
    path("otp/validate-otp/", views.OtpValidationView.as_view(), name="validate-otp"),
]
