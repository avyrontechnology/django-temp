import ast
import json
import socket
from datetime import datetime

from constants.loader.constant import ADMIN_NOTIFICATION_EMAILS
from django.shortcuts import render
from django.template.loader import render_to_string
from middleware.request_logger import request_context
from rest_framework import status
from rest_framework.renderers import JSONRenderer
from utils.email_helper import send_email_helper

from fmgeadda.fmgeadda_log import Log
from fmgeadda.response import ErrorAPIResponse
from fmgeadda.settings import ENV

logger = Log.get_default_logger()


class ExceptionMiddleware:
    """ExceptionMiddleware will handle unhandled exception on server."""

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        return response

    def process_exception(self, request, exception):
        logger.info("Execption request dict: {}".format(request.__dict__))
        logger.error("Execption on server, Ex: {}".format(str(exception)))

        request_id = getattr(request_context, "request_id", "N/A")
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        server_ip = socket.gethostbyname(socket.gethostname())
        if "admin" in request.path:
            template_name = "admin/admin_error.html"
            return render(request, template_name, {"error_message": exception})

        payload_str = request.body.decode("utf-8").strip()
        payload = json.loads(payload_str) if payload_str else None

        path = request.path_info

        end_domain = {
            "DEV": "https://medwayedu-dev.makunaiglobal.ai",
            "QA": "https://medwayedu-qa.makunaiglobal.ai",
            "PROD": "https://medwayedu.makunaiglobal.ai",
        }

        domain_url = end_domain.get(ENV)
        url = f"{domain_url}{path}"

        request_details = {
            "HTTP Method": request.method,
            "URL": url,
            "Request Id": request_id,
            "Environment": ENV,
            "SERVER IP ADDRESS": server_ip,
            "Timestamp": timestamp,
            "Payload": payload,
            "User Agent": request.headers.get("User-Agent", "N/A"),
            "Remote Address": request.META.get("REMOTE_ADDR", "N/A"),
        }

        user_info = {}
        user = request.user
        if user:
            user_info = {
                "User ID": user.id,
                "Name": user.name,
            }

        subject = "Medway({}) Breaking!!!!!".format(ENV)

        body = render_to_string(
            "server_error_email.html",
            {
                "message": "An exception occurred on the {} server".format(ENV),
                "exception": str(exception),
                "request_details": request_details,
                "user_info": user_info,
            },
        )
        admin_emails = ast.literal_eval(ADMIN_NOTIFICATION_EMAILS)

        send_email_helper(subject, body, admin_emails)

        response = ErrorAPIResponse(
            message=str(exception), status=status.HTTP_400_BAD_REQUEST
        )
        response.accepted_renderer = JSONRenderer()
        response.accepted_media_type = "application/json"
        response.renderer_context = {}
        response.render()
        return response
