from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('go/<int:pk>/', views.open_link, name='open_link'),
    path('report/<int:pk>/', views.report_expired, name='report_expired'),
    path('manage/login/', views.manage_login, name='manage_login'),
    path('manage/logout/', views.manage_logout, name='manage_logout'),
    path('manage/', views.manage_links, name='manage_links'),
    path('manage/<int:pk>/toggle/', views.toggle_link_status, name='toggle_link_status'),
    path('manage/<int:pk>/delete/', views.delete_link, name='delete_link'),
    path('manage/reports/<int:pk>/resolve/', views.resolve_report, name='resolve_report'),
    path('manage/reports/<int:pk>/expire-link/', views.expire_reported_link, name='expire_reported_link'),
    path('manage/reports/<int:pk>/delete/', views.delete_report, name='delete_report'),
    path("ping/", views.ping, name="ping"),
]
