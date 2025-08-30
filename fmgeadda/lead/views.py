# lead/views.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from .models import Lead
from .serializers import LeadSerializer
from .helper import submit_to_collegehai,submit_to_maglo

from fmgeadda_log.log import Log
logger = Log.get_default_logger()


class LeadAPIView(APIView):
    """Handles both creating and listing leads"""

    def get(self, request):
        """GET - List all leads"""
        leads = Lead.objects.all().order_by("-created_at")
        serializer = LeadSerializer(leads, many=True)
        return Response({
            "success": True,
            "count": leads.count(),
            "data": serializer.data
        }, status=status.HTTP_200_OK)

    def post(self, request):
        """POST - Create a new lead"""

        try:
            lead_form_data = request.data
            full_name = lead_form_data.get("full_name")
            email = lead_form_data.get("email")
            phone_number = lead_form_data.get("phone_number")

            logger.info("Ignou service lead API request data: %s", request.data)

            # Full name validation
            if not full_name or not str(full_name).strip():
                return Response({
                    "success": False,
                    "message": "Missing required field: full_name"
                }, status=status.HTTP_400_BAD_REQUEST)

            # Email validation
            if not email or not str(email).strip():
                return Response({
                    "success": False,
                    "message": "Missing required field: email"
                }, status=status.HTTP_400_BAD_REQUEST)

            # Phone number validation
            if not phone_number or not str(phone_number).strip():
                return Response({
                    "success": False,
                    "message": "Missing required field: phone_number"
                }, status=status.HTTP_400_BAD_REQUEST)

            # Phone number should be exactly 10 digits
            phone_str = str(phone_number).strip()
            if not phone_str.isdigit() or len(phone_str) != 10:
                return Response({
                    "success": False,
                    "message": "Please enter a valid 10-digit phone number"
                }, status=status.HTTP_400_BAD_REQUEST)

            # Check if phone number already exists
            existing_lead = Lead.objects.filter(phone_number=phone_str).first()
            if existing_lead:
                # Increase visit_count if already exists
                existing_lead.visit_count = (existing_lead.visit_count or 0) + 1
                existing_lead.save(update_fields=["visit_count", "updated_at"])
                logger.info("Lead already exists. Visit count increased: %s", existing_lead)

                serializer = LeadSerializer(existing_lead)
                return Response({
                    "success": True,
                    "message": "Lead already exists. Visit count increased.",
                    "data": serializer.data
                }, status=status.HTTP_200_OK)

            # Otherwise save new lead with visit_count = 1
            lead_form_data["visit_count"] = 1
            serializer = LeadSerializer(data=lead_form_data)
            if serializer.is_valid():
                lead = serializer.save()
                logger.info("Lead is successfully saved in IGNOU Service Lead table: %s", lead)

                # Call helper functions after saving
                collegehai_response = submit_to_collegehai(lead_form_data)
                maglo_response = submit_to_maglo(lead_form_data)
                logger.info("Collegehai API response: %s | Maglo API response: %s", collegehai_response, maglo_response)

                return Response({
                    "success": True,
                    "message": "Lead created successfully",
                    "data": serializer.data
                }, status=status.HTTP_201_CREATED)

            return Response({
                "success": False,
                "errors": serializer.errors
            }, status=status.HTTP_400_BAD_REQUEST)

        except Exception as e:
            logger.error("Unexpected error in IGNOU Lead API: %s", str(e), exc_info=True)
            return Response({
                "success": False,
                "message": "Something went wrong while creating lead. Please try again later."
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)



class LeadDetailAPIView(APIView):
    """GET - Retrieve a single lead by ID"""

    def get(self, request, pk):
        lead = get_object_or_404(Lead, pk=pk)
        serializer = LeadSerializer(lead)
        return Response({
            "success": True,
            "data": serializer.data
        }, status=status.HTTP_200_OK)
