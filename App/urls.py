from django.urls import path
from views import *

urlpatterns = [
    path('', registerMemberView, name='register'),
]