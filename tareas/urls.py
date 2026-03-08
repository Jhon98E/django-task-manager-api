from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import TareaViewSet, RegistrarView

router = DefaultRouter()
router.register('tareas', TareaViewSet, basename='tareas')

urlpatterns = [
    path('registrar/', RegistrarView.as_view(), name='registrar'),
    path('', include(router.urls)),
]