from django.urls import path
from django.contrib.auth import views as auth_views
from . import views
from django.contrib import admin
from django.urls import path


urlpatterns = [
    # ----- Public Pages -----
    #path('', views.home_view, name='home'),
    path('about/', views.about_view, name='about'),
    path('services/', views.services_view, name='services'),
    path('contact/', views.contact_view, name='contact'),

    # ----- Menu & Search -----
     path('menu/', views.menu_view, name='menu'),
    path('add-order/', views.add_order, name='add_order'),
    path('search/', views.search_view, name='search'),

    # ----- Cart & Orders -----
    path('order/', views.order_view, name='order'),
    path('add-to-cart/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('place-order/', views.place_order, name='place_order'),
    path('orders/', views.order_list, name='order_list'),

    # ----- Authentication -----
    #path('login/', views.login_view, name='login'),
    path('signup/', views.signup_view, name='signup'),
    path('logout/', views.logout_view, name='logout'),

    # ----- Dashboard & Product CRUD -----
    path('dashboard/', views.dashboard, name='dashboard'),
    path('product/create/', views.product_create, name='product_create'),
    path('product/edit/<int:pk>/', views.product_edit, name='product_edit'),
    path('product/delete/<int:pk>/', views.product_delete, name='product_delete'),

    path("", views.home, name="home"),
    path("login/", views.user_login_view, name="login"),
    path("signup/", views.signup_view, name="signup"),
    path("admin-login/", views.admin_login_view, name="admin_login"),
    path("dashboard/", views.dashboard_view, name="dashboard"),
    # path("admin/", admin.site.urls),  # <- ab error nahi aayega
]
