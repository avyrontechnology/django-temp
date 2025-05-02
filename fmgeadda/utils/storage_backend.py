# storage_backends.py
from django.conf import settings
from django.core.files.storage import FileSystemStorage
from storages.backends.s3boto3 import S3Boto3Storage

class LocalFileSystemStorage(FileSystemStorage):
    def __init__(self, *args, **kwargs):
        kwargs.setdefault("location", "media")
        kwargs.setdefault("base_url", "/media/")
        super().__init__(*args, **kwargs)


class DigitalOceanStorage(S3Boto3Storage):
    name = "fmge-adda"
    bucket_name = settings.DO_STORAGE_BUCKET_NAME
    access_key = settings.DO_ACCESS_KEY_ID
    secret_key = settings.DO_SECRET_ACCESS_KEY
    endpoint_url = settings.DO_S3_ENDPOINT_URL
    default_acl = "public-read"
    file_overwrite = False
    location = settings.STORAGE_BASE
    signature_version = "s3v4"



def select_storage():
    return LocalFileSystemStorage() if settings.DEBUG else DigitalOceanStorage()

