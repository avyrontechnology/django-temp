from django_filters import rest_framework as filters
from rest_framework import status, viewsets
from rest_framework.permissions import IsAuthenticated

from fmgeadda.response import APIResponse
from fmgeadda_log.log import Log
from user_properties.constants import (
    GET_USER_PROPERTY_KEYS,
    USER_PROPERTIES_FILTERS,
    USER_PROPERTIESVIEW_HTTP_METHODS,
)
from user_properties.models import UserProperty
from user_properties.serializers import UserPopertySerializer

logger = Log().get_default_logger()


class UserpropertiesViewSet(viewsets.ModelViewSet):
    serializer_class = UserPopertySerializer
    queryset = UserProperty.objects.all()
    permission_classes = [IsAuthenticated]
    filter_backends = (filters.DjangoFilterBackend,)
    filterset_fields = USER_PROPERTIES_FILTERS
    http_method_names = USER_PROPERTIESVIEW_HTTP_METHODS

    def list(self, request, *args, **kwargs):
        user = request.user
        data = (
            self.get_queryset()
            .filter(user_id=user.id, key__in=GET_USER_PROPERTY_KEYS)
            .values("key", "value")
        )
        logger.info("Retrieved user properties for user: %s" % user.id)
        return APIResponse(data={"data": data}, status=status.HTTP_200_OK)
