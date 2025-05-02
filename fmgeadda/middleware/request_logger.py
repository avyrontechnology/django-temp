"""
Middleware to log requests and responses.
"""

import json
import logging
import socket
import time
import uuid

import jwt
from django.conf import settings
from middleware.constants import ONE_WEEK_CACHING_LIFELINE

from fmgeadda_log.log import Log

request_logger = Log.get_default_logger()


class RequestContext:
    def __init__(self):
        self.request_id = None


# Initialize RequestContext object
request_context = RequestContext()


class RequestLogMiddleware:
    """Request Logging Middleware."""

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        start_time = time.monotonic()
        log_data = {
            "remote_address": request.META["REMOTE_ADDR"],
            "server_hostname": socket.gethostname(),
            "request_method": request.method,
            "request_path": request.get_full_path(),
        }
        # Only logging "*/api/*" patterns
        if "/admin/" not in str(request.get_full_path()):
            try:
                req_body = (
                    json.loads(request.body.decode("utf-8")) if request.body else {}
                )
                log_data["request_body"] = req_body
            except UnicodeDecodeError:
                # Handle the UnicodeDecodeError, e.g., for binary data like images
                log_data["request_body"] = "data (image upload)"

        # request passes on to controller
        response = self.get_response(request)

        # add runtime to our log_data
        if response and response["content-type"] == "application/json":
            response_body = json.loads(response.content.decode("utf-8"))
            log_data["response_body"] = response_body
        log_data["run_time"] = time.time() - start_time

        request_logger.info(msg=log_data)

        return response


class RequestIDMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        jwt_token = (
            request.META.get("HTTP_AUTHORIZATION", "").replace("Bearer", "").strip()
        )

        phone_number = None

        if jwt_token:
            # cache_key = "PhoneNumber:{}".format(jwt_token)
            try:
                # phone_number = CacheHelper.get_data(cache_key)
                if not phone_number:
                    payload = jwt.decode(
                        jwt_token,
                        settings.SIMPLE_JWT["SIGNING_KEY"],
                        algorithms=["HS256"],
                    )
                    phone_number = payload.get("phone_number")
                    # CacheHelper.set_data(
                    #     cache_key, phone_number, ONE_WEEK_CACHING_LIFELINE
                    # )
                # Decode the JWT token

            except jwt.InvalidTokenError:
                # Handle invalid or missing JWT token
                phone_number = None
        else:
            # Handle case where JWT token is not present
            phone_number = None

        # Attach the Phone NUmber to the RequestContext object
        request_context.phone_number = phone_number

        # Attach the request ID to the RequestContext object
        request_context.request_id = str(uuid.uuid4()).replace("-", "")
        return self.get_response(request)


class RequestIDFilter(logging.Filter):
    def filter(self, record):
        # Get the request_id from the RequestContext object
        request_id = getattr(request_context, "request_id", "N/A")
        record.request_id = request_id
        return True


class PhoneNumberFilter(logging.Filter):
    def filter(self, record):
        request_phone_number = getattr(request_context, "phone_number", "N/A")
        record.phone_number = request_phone_number
        return True
