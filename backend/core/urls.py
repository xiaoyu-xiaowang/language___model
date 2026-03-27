from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    TransferRecordViewSet, CustomDictionaryViewSet,
    style_transfer, train_dictionary, get_training_progress,
    deepseek_proxy, multimodal_extract, submit_feedback,
    login_user, register_user, logout_user
)

router = DefaultRouter()
router.register(r'records', TransferRecordViewSet)
router.register(r'dictionaries', CustomDictionaryViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('auth/login/', login_user, name='login'),
    path('auth/register/', register_user, name='register'),
    path('auth/logout/', logout_user, name='logout'),
    path('transfer/', style_transfer, name='style_transfer'),
    path('train/', train_dictionary, name='train_dictionary'),
    path('train/progress/', get_training_progress, name='train_progress'),
    path('deepseek/', deepseek_proxy, name='deepseek_proxy'),
    path('multimodal/extract/', multimodal_extract, name='multimodal_extract'),
    path('feedback/', submit_feedback, name='submit_feedback'),
]
