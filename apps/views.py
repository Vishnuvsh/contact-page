from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import AllowAny, IsAdminUser
from .models import ContactPage
from .serializers import ContactPageSerializer


class ContactViewSet(ModelViewSet):
    queryset = ContactPage.objects.all().order_by("-created_at")
    serializer_class = ContactPageSerializer

    def get_permissions(self):
        if self.action == "create":
            return [AllowAny()]
        return [IsAdminUser()]