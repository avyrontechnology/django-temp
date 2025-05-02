import os
import tempfile

from django.core.exceptions import ValidationError
from django.utils.translation import gettext as _
from media import constants
from PIL import Image
from fmgeadda_log.log import Log

log = Log
logger = log.get_default_logger()


class MaxImageSizeValidator:
    @classmethod
    def validate_file_size(cls, file):
        try:
            logger.info("Validating image file size.")
            file_size = file.size
            if file_size > constants.MAX_SIZE_BYTES_IMAGE:
                logger.error(
                    f"Image size exceeds the maximum allowed size of {constants.MAX_SIZE_BYTES_IMAGE // (1024 * 1024)}MB."
                )
                raise ValidationError(
                    f"Image size exceeds the maximum allowed size of {constants.MAX_SIZE_BYTES_IMAGE // (1024 * 1024)}MB."
                )
            logger.info("Image file size validation successful.")
        except Exception as e:
            logger.error(f"Exception occured in validate_file_size Ex: {str(e)}")
            raise ValidationError(str(e))


class MaxVideoSizeValidator:
    @classmethod
    def validate_video_file_size(cls, file):
        try:
            file_size = file.size
            if file_size > constants.MAX_SIZE_BYTES_VIDEO:
                logger.error(
                    f"Video file size exceeds the maximum allowed size of {constants.MAX_SIZE_BYTES_VIDEO / (1024 * 1024)} MB."
                )
                raise ValidationError(
                    f"Video file size exceeds the maximum allowed size of {constants.MAX_SIZE_BYTES_VIDEO / (1024 * 1024)} MB."
                )
        except Exception as e:
            logger.error(f"Exception occured in validate_video_file_size Ex: {str(e)}")
            raise ValidationError(str(e))


class MaxAudioSizeValidator:
    @classmethod
    def validate_audio_file_size(cls, file):
        try:
            logger.info("Validating video file size.")
            file_size = file.size
            if file_size > constants.MAX_SIZE_BYTES_AUDIO:
                logger.error(
                    f"Audio file size exceeds the maximum allowed size of {constants.MAX_SIZE_BYTES_AUDIO / (1024 * 1024)} MB."
                )
                raise ValidationError(
                    f"Audio file size exceeds the maximum allowed size of {constants.MAX_SIZE_BYTES_AUDIO / (1024 * 1024)} MB."
                )
            logger.info("Video file size validation successful.")
        except Exception as e:
            logger.error(f"Exception occured in validate_audio_file_size Ex: {str(e)}")
            raise ValidationError(str(e))


class MaxPDFSizeValidator:
    @classmethod
    def validate_file_size(cls, file):
        try:
            logger.info("Validating audio file size.")
            file_size = file.size
            if file_size > constants.MAX_SIZE_BYTES_DOC:
                logger.error(
                    f"PDF file size exceeds the maximum allowed size of {constants.MAX_SIZE_BYTES_DOC // (1024 * 1024)}MB."
                )
                raise ValidationError(
                    f"PDF file size exceeds the maximum allowed size of {constants.MAX_SIZE_BYTES_DOC // (1024 * 1024)}MB."
                )
            logger.info("Audio file size validation successful.")
        except Exception as e:
            logger.error(str(e))
            raise ValidationError(
                f"Exception occured in validate_file_size Ex: {str(e)}"
            )


class AllowedImageFormatValidator:
    @classmethod
    def validate_file_extension(cls, file):
        try:
            logger.info("Validating image file extension.")
            ext = os.path.splitext(file.name)[1]  # [0] returns path+filename
            if not ext.lower() in constants.IMAGE_EXTENSIONS:
                supported_extensions = ", ".join(constants.IMAGE_EXTENSIONS)
                error_message = f"Unsupported file extension. Supported extensions are: {supported_extensions}"
                logger.error(error_message)
                raise ValidationError(error_message)
            logger.info("Image file extension validation successful.")
        except Exception as e:
            logger.error(f"Exception occured in validate_file_extension Ex: {str(e)}")
            raise ValidationError(str(e))


class AllowedVideoFormatValidator:
    @classmethod
    def validate_file_extension(cls, file):
        try:
            logger.info("Validating video file extension.")
            ext = os.path.splitext(file.name)[1]  # [0] returns path+filename
            if not ext.lower() in constants.VIDEO_EXTENSIONS:
                supported_extensions = ", ".join(constants.VIDEO_EXTENSIONS)
                error_message = f"Unsupported file extension. Supported extensions are: {supported_extensions}"
                logger.error(error_message)
                raise ValidationError(error_message)
            logger.info("Video file extension validation successful.")
        except Exception as e:
            logger.error(f"Exception occured in validate_file_extension Ex: {str(e)}")
            raise ValidationError(str(e))


class AllowedAudioFormatValidator:
    @classmethod
    def validate_file_extension(cls, file):
        try:
            logger.info("Validating audio file extension.")
            ext = os.path.splitext(file.name)[1]  # [0] returns path+filename
            if not ext.lower() in constants.AUDIO_EXTENSIONS:
                supported_extensions = ", ".join(constants.AUDIO_EXTENSIONS)
                error_message = f"Unsupported file extension. Supported extensions are: {supported_extensions}"
                logger.error(error_message)
                raise ValidationError(error_message)
            logger.info("Audio file extension validation successful.")
        except Exception as e:
            logger.error(f"Exception occured in validate_file_extension Ex: {str(e)}")
            raise ValidationError(str(e))


class AllowedPDFFormatValidator:
    @classmethod
    def validate_file_extension(cls, file):
        try:
            logger.info("Validating PDF file extension.")
            ext = os.path.splitext(file.name)[1]
            if not ext.lower() in constants.DOC_EXTENSIONS:
                supported_extensions = ", ".join(constants.DOC_EXTENSIONS)
                error_message = f"Unsupported file extension. Supported extensions are: {supported_extensions}"
                logger.error(error_message)
                raise ValidationError(error_message)
            logger.info("PDF file extension validation successful.")
        except Exception as e:
            logger.error(f"Exception occured in validate_file_extension Ex: {str(e)}")
            raise ValidationError(str(e))


class ImagePixelSizeValidator:
    """A class for validating the pixel size of an image."""

    @classmethod
    def calculate_image_dimensions(cls, image):
        """
        Calculate the width and height of the given image.

        Parameters:
        - image (str): The path to the image file.

        Returns:
        - (int, int): Tuple containing the width and height of the image.
        """
        try:
            logger.info("Calculating image dimensions.")
            img = Image.open(image)
            return img.size
        except Exception as e:
            logger.error(
                f"Exception occured in calculate_image_dimensions Ex: {str(e)}"
            )
            raise ValidationError(str(e))

    @classmethod
    def validate_image_pixel_size(cls, image):
        """
        Validate the pixel size of the given image.

        Parameters:
        - image (str): The path to the image file to be validated.

        Raises:
        - ValidationError: If the image dimensions do not meet the required size.
        - Exception: If an error occurs while processing the image.
        """
        try:
            logger.info("Validating image pixel size.")
            # Get the actual dimensions of the image
            actual_width, actual_height = cls.calculate_image_dimensions(image)

            logger.info(f"Image resolution: {actual_width}x{actual_height}")

            # Check if the image dimensions meet the requirements
            if (
                actual_width != constants.REQUIRED_WIDTH
                or actual_height != constants.REQUIRED_HEIGHT
            ):
                error_message = f"Image dimensions should be at least {constants.REQUIRED_WIDTH}x{constants.REQUIRED_HEIGHT} pixels."
                logger.error(error_message)
                raise ValidationError(error_message)

            logger.info("Image pixel size validation successful.")
        except Exception as e:
            logger.error(f"Exception occured in validate_image_pixel_size Ex: {str(e)}")
            raise ValidationError(str(e))

    @classmethod
    def validate_faculty_image_pixel_size(cls, image):
        """
        Validate the pixel size of the given image.

        Parameters:
        - image (str): The path to the image file to be validated.

        Raises:
        - ValidationError: If the image dimensions do not meet the required size.
        - Exception: If an error occurs while processing the image.
        """
        try:
            logger.info("Validating faculty image pixel size.")
            # Get the actual dimensions of the image
            actual_width, actual_height = cls.calculate_image_dimensions(image)

            logger.info(f"Image resolution: {actual_width}x{actual_height}")

            # Check if the image dimensions meet the requirements
            if (
                actual_width != constants.ANOTHER_REQUIRED_WIDTH
                or actual_height != constants.ANOTHER_REQUIRED_HEIGHT
            ):
                error_message = f"Image dimensions should be at least {constants.ANOTHER_REQUIRED_WIDTH}x{constants.ANOTHER_REQUIRED_WIDTH} pixels."
                logger.error(error_message)
                raise ValidationError(error_message)
            logger.info("Faculty image pixel size validation successful.")
        except Exception as e:
            logger.error(
                f"Exception occured in validate_faculty_image_pixel_size Ex: {str(e)}"
            )
            raise ValidationError(str(e))

