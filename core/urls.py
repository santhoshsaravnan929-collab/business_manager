from django.urls import path
from .views import *

urlpatterns = [
    path('', dashboard),
    path('customers/', customers),
    path('bookings/', bookings),
    path('analytics/', analytics),
    path('login/', login_view),
    path('logout/', logout_view),
]
