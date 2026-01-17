from django.urls import path, include
from rest_framework.routers import DefaultRouter
from apps.views import ContactViewSet

router = DefaultRouter()
router.register(r"contact", ContactViewSet, basename= "contact-page")

urlpatterns = [
    path('',include(router.urls)),
]
