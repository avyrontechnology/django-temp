import requests
from .constants import (
    MAGLO_API_URL,
    COLLEGE_HAI_API_URL,
    DISTANCE_ADMISSIONS_SOURCE_KEY,
    ONLINE_CHANNEL_KEY,
    ORIGIN_KEY
)
from fmgeadda_log.log import Log

logger = Log.get_default_logger()


def submit_to_collegehai(payload):
    """Send lead data to CollegeHai API"""

    collegehai_payload = {
        "origin_key": ORIGIN_KEY,
        "name": payload.get("full_name"),
        "email": payload.get("email"),
        "mobile": payload.get("phone_number"),
        "city": payload.get("city"),
        "state": payload.get("state"),
        "source": "IGNOU GetAdmissionINFO",
        "is_online_interested": True,
        "course": payload.get("course"),
        "college_name": payload.get("college"),
    }

    logger.info("Sending lead to Collegehai API with payload data: %s", collegehai_payload)

    try:
        response = requests.post(
            COLLEGE_HAI_API_URL,
            headers={"Content-Type": "application/json", "Accept": "application/json"},
            json=collegehai_payload,
            timeout=10,
        )
        return response.json()
    except Exception as e:
        logger.error("Error calling CollegeHai API: %s", str(e), exc_info=True)
        return {"error": "CollegeHai API request failed"}


def submit_to_maglo(payload):
    """Send lead data to Maglo API"""

    phone_number = f"+91{payload.get('phone_number')}"
    maglo_api_payload = {
        "lead_data": {
            "name": payload.get("full_name"),
            "email": payload.get("email"),
            "phone_number": phone_number,
            "whatsapp_number": phone_number,
            "lead_type": "",
            "country": "string",
            "state": "string",
            "city": "string",
        },
        "lead_source_dataset": {
            "channel": "IGNOU GetAdmissionINFO",
            "campaign": "website",
            "adset": "website",
        },
        "custom_fields": [
            {"university-specific_details-online-courses-2": payload.get("college")},
            {"course-specific_details-online-courses-2": payload.get("course")},
        ],
    }

    logger.info("Sending lead to Maglo API with payload data: %s", maglo_api_payload)

    try:
        response = requests.post(
            f"{MAGLO_API_URL}?source_key={DISTANCE_ADMISSIONS_SOURCE_KEY}&channel_key={ONLINE_CHANNEL_KEY}",
            headers={"Content-Type": "application/json", "Accept": "application/json"},
            json=maglo_api_payload,
            timeout=10,
        )
        return response.json()
    except Exception as e:
        logger.error("Error calling Maglo API: %s", str(e), exc_info=True)
        return {"error": "Maglo API request failed"}
