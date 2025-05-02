import uuid

from fmgeadda_log.log import Log

logger = Log.get_default_logger()


class MediaHelper(object):
    def __init__(self) -> None:
        pass

    @classmethod
    def _generate_unique_filename(cls):
        return uuid.uuid1()

    @classmethod
    def get_image_filename(cls, instance, filename) -> str:
        logger.info("Generating image filename.")
        dir_name = "images"
        uid = cls._generate_unique_filename()
        ext = filename.split(".")[-1]
        filename = "{}/{}.{}".format(dir_name, uid, ext)
        logger.info(f"Image filename generated: {filename}")
        return filename

    @classmethod
    def get_profile_image_filename(cls, instance, filename) -> str:
        logger.info("Generating profile image filename.")
        dir_name = "profile-images"
        uid = cls._generate_unique_filename()
        ext = filename.split(".")[-1]
        filename = "{}/{}.{}".format(dir_name, uid, ext)
        logger.info(f"Profile image filename generated: {filename}")
        return filename

    @classmethod
    def get_filename(cls, instance, filename) -> str:
        logger.info("Generating filename.")
        dir_name = ""
        uid = cls._generate_unique_filename()
        ext = filename.split(".")[-1]
        if ext == "mp3":
            dir_name = "audio"
        elif ext == "mp4":
            dir_name = "video"
        elif ext == "pdf":
            dir_name = "pdf"
        else:
            dir_name = "default"
        filename = "{}/{}.{}".format(dir_name, uid, ext)
        logger.info(f"Filename generated: {filename}")
        return filename
