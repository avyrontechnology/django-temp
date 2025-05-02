from constants.models import MediaConstant

media_const_dict = {}
try:
    media_const_list = MediaConstant.objects.all()
    for media_constant in media_const_list:
        media_const_dict[media_constant.key_name] = (
            media_constant.media.url if media_constant.media else ""
        )
except Exception as ex:
    print("Exception occured while loading media_const_dict", str(ex))


# After adding the media constant below make sure to add it in "key_name_list" also in constants/management/commands/refresh_constants, and then run command "python manage.py refresh_constants" in terminal.

# Image constants for Why choose us page below for referrence
CAROUSEL_IMAGE_1 = media_const_dict.get("CAROUSEL_IMAGE_1")
