from rest_framework.urlpatterns import path
from .views import authorworkAPIView

urlpatterns = [
    path('authorwork/', authorworkAPIView.as_view(), name='address-list'),
    path('authorwork/<int:pk>/', authorworkAPIView.as_view(), name='address-detail'),
    path('authorwork/', authorworkAPIView.as_view(), name='address-list'),
    path('authorwork/<int:pk>/', authorworkAPIView.as_view(), name='address-detail'),
]
