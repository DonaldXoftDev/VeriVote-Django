from django.urls import path

from verivote.views import admin_views, auth_views, organizer_views, public_views

urlpatterns = [
    path("", public_views.home_view, name="home"),
    path("register/", auth_views.register_view, name="register"),
    path("login/", auth_views.login_view, name="login"),
    path("logout/", auth_views.logout_view, name="logout"),
    path("admin-panel/", admin_views.admin_panel_view, name="admin-panel"),
    path("organizer/lobby/", organizer_views.lobby_view, name="organizer-lobby"),
    path("organizer/dashboard/", organizer_views.dashboard_view, name="organizer-dashboard"),
]
