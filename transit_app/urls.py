from django.urls import path
from .views import home_view, debug_view, mqtt_logs_view

urlpatterns = [
    path('', home_view, name='home'),
    path('debug', debug_view, name='debug'),
    path('mqtt/logs', mqtt_logs_view, name='mqtt_logs'),
]
