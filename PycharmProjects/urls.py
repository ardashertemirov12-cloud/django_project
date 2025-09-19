from django.urls import path
from .views import shahar, viloyat, mamlakat, shahar_viloyat, shahar_viloyat_mamlakat


urlpatterns = [
    path('shahar/', shahar),
    path('viloyat/', viloyat),
    path('mamlakat/', mamlakat),
    path('shahar/viloyat/', shahar_viloyat),
    path('shahar/viloyat/mamlakat/', shahar_viloyat_mamlakat),

]














