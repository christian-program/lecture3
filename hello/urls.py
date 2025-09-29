from django.urls import path
from .views import index, greet

urlpatterns = [
    path("", index, name="index"),
    path("<str:name>/", greet, name="greet"),
]