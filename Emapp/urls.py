from django.urls import path
from Emapp import views

urlpatterns = [

    path('index_page/', views.index_page, name='index_page'),

    path('login_page', views.login_page, name='login_page'),
    path('admin_login/', views.admin_login, name='admin_login'),
    path('admin_logout/', views.admin_logout, name='admin_logout'),

    path('add_category/', views.add_category, name='add_category'),
    path('save_category/', views.save_category, name='save_category'),
    path('view_category/', views.view_category, name='view_category'),
    path('edit_category/<int:category_id>/', views.edit_category, name='edit_category'),
    path('update_category/<int:category_id>/', views.update_category, name='update_category'),
    path('delete_category/<int:category_id>/', views.delete_category, name='delete_category'),

    path('add_product/', views.add_product, name='add_product'),
    path('save_product/', views.save_product, name='save_product'),
    path('view_products/', views.view_products, name='view_products'),
    path('edit_product/<int:product_id>/', views.edit_product, name='edit_product'),
    path('update_product/<int:product_id>/', views.update_product, name='update_product'),
    path('delete_product/<int:product_id>/', views.delete_product, name='delete_product'),

    path('view_messages/', views.view_messages, name='view_messages'),
    path('view-users/', views.view_users, name='view_users'),
    path('delete-user/<int:user_id>/', views.delete_user, name='delete_user'),
    path('go_to_customer_home/', views.go_to_customer_home, name='go_to_customer_home'),
]