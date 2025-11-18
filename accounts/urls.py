from django.urls import path
from django.contrib.auth import views as auth_views
from .views import *

app_name='accounts'

urlpatterns = [
    path("login/",login_view,name='login'),
    path("logout/",logout_view,name="logout"),
    path("signup/",signup_view,name="signup"),
    path("password_reset/",password_reset_view,name="password_reset"),
    path(
        "reset/<uidb64>/<token>/",
        CustomPasswordResetConfirmView.as_view(),
        name="password_reset_confirm",
    ),
]
