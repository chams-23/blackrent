from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='app_home'),
    path('voitures/', views.car_list, name='app_cars'),
    path('voiture/<int:car_id>/', views.car_show, name='app_car_show'),
    path('register/', views.register, name='register'),
    path('admin-dashboard/', views.admin_dashboard, name='app_admin_dashboard'),
    path('admin-dashboard/cars/', views.admin_car_list, name='admin_car_list'),
    path('admin-dashboard/cars/add/', views.admin_car_add, name='admin_car_add'),
    path('admin-dashboard/cars/edit/<int:car_id>/', views.admin_car_edit, name='admin_car_edit'),
    path('admin-dashboard/cars/delete/<int:car_id>/', views.admin_car_delete, name='admin_car_delete'),
    path('admin-dashboard/users/', views.admin_user_list, name='admin_user_list'),
    path('admin-dashboard/users/delete/<int:user_id>/', views.admin_user_delete, name='admin_user_delete'),
    path('admin-dashboard/locations/', views.admin_location_list, name='admin_location_list'),
    path('admin-dashboard/reservations/', views.admin_reservation_list, name='admin_reservation_list'),
    path('admin-dashboard/reservations/update-status/<int:res_id>/', views.admin_reservation_update_status, name='admin_reservation_update_status'),
    path('notifications/read/<int:notif_id>/', views.mark_notification_read, name='mark_notification_read'),
    path('mes-reservations/', views.mes_reservations, name='app_mes_reservations'),
    path('voiture/<int:car_id>/reserver/', views.reservation_new, name='app_reservation_new'),
]
