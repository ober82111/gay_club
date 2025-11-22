from django.urls import path
from . import views


urlpatterns = [
    path('', views.index),
    path('GAY1', views.gay1),
    path('GAY2', views.gay2),
]
