from django.urls import path

from biblioteca.views import biblioteca


urlpatterns = [
    path('', biblioteca, name='index'),
]
