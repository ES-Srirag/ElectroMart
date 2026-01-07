from django.urls import path
from webapp import views

urlpatterns = [
    path('home_page/', views.home_page, name='home_page'),
    path('about_page/', views.about_page, name='about_page'),
    path('popular_products/', views.popular_products, name='popular_products'),
    path('contact_us/', views.contact_us, name='contact_us'),
    path('filtered_products/<product_category>/', views.filtered_products, name='filtered_products'),
    path('single_product/<int:product_id>/', views.single_product, name='single_product'),
    path('save_registration/', views.save_registration, name='save_registration'),
    path('user_registration/', views.user_signup, name='user_registration'),
    path('user_signin/', views.user_signin, name='user_signin'),
    path('', views.user_login, name='login'),
    path('user_logout/', views.user_logout, name='user_logout'),
    path('contact_page/', views.contact_page, name='contact_page'),
    path('save_contact/', views.save_contact, name='save_contact'),
    path('add_cart/', views.add_cart, name='add_cart'),
    path('checkout/', views.checkout, name='checkout'),
    path('checkout_save/', views.checkout_save, name='checkout_save'),
    path('save_cart/', views.save_cart, name='save_cart'),
    path('remove-cart/<int:item_id>/', views.remove_cart_item, name='remove_cart_item'),
    path('cart/', views.view_cart, name='view_cart'),
    path('payment/', views.payment, name='payment'),

]
