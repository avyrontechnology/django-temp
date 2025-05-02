from constants.models import Constant, DynamicVariable, MediaConstant
from django.core.management.base import BaseCommand

from fmgeadda_log.log import Log

logger = Log.get_default_logger()


class Command(BaseCommand):
    """
    Create constants in the database if they do not exist.

    Usage: python manage.py refresh_constants
    """

    help = "Create constants in the database if they do not exist"

    def handle(self, *args, **options):
        """
        Handle the command execution.
        """
        key_name_model_mapping = [
            (
                [
                ],
                DynamicVariable,
            ),
            (
                [
                    "CAROUSEL_IMAGE_1",
                ],
                MediaConstant,
            ),
            (
                [
                    "AUTOMATION_USERS_LIST",
                ],
                Constant,
            ),
        ]

        for key_names, model in key_name_model_mapping:
            for key_name in key_names:
                existing_constants = model.objects.values_list("key_name", flat=True)
                if key_name not in existing_constants:
                    # Create the constant if it doesn't exist
                    if model == MediaConstant:
                        model.objects.create(key_name=key_name, media="")
                    else:
                        model.objects.create(key_name=key_name, key_value="")

                    logger.info(f"Created {key_name} in {model.__name__}.")
                    self.stdout.write(
                        self.style.SUCCESS(f"Created {key_name} in {model.__name__}.")
                    )
                else:
                    logger.info(f'Already exists "{key_name}" in "{model.__name__}".')
                    self.stdout.write(
                        self.style.SUCCESS(
                            f'Already exists "{key_name}" in "{model.__name__}".'
                        )
                    )

        logger.info("Constants creation completed.")
        self.stdout.write(self.style.SUCCESS("Constants creation completed."))

