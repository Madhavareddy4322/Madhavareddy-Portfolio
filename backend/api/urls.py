from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ProjectViewSet, DashboardStatViewSet, api_root, save_contact_message, ContactViewSet

router = DefaultRouter()
router.register(r'projects', ProjectViewSet)
router.register(r'stats', DashboardStatViewSet)

urlpatterns = [
    path('', api_root, name='api-root'),
    path('contact/', save_contact_message, name='save-contact-message'),
]

urlpatterns += [    
    path('', include(router.urls)),
]