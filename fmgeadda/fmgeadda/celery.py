from __future__ import absolute_import

import os

from celery import Celery
from django.conf import settings

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "fmgeadda.settings")

# print("CELERY_BROKER_URL---------------->", settings.CELERY_BROKER_URL)
app = Celery("fmgeadda", broker=settings.CELERY_BROKER_URL)
app.config_from_object("django.conf:settings", namespace="CELERY")
app.autodiscover_tasks()
