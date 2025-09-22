from django.urls import path
from .views import PhotoApi

urlpatterns= [
    path('bgremove/' , PhotoApi.as_view() , name='bgremove')
]