from django.urls import path
from .views.auth_view import renderRegisterForm,renderLoginForm
from .views.home_view import renderHomePage

urlpatterns = [
    path('register/',renderRegisterForm,name='register'),
    path('login/',renderLoginForm,name='login'),
    path('',renderHomePage,name='home'),    
]