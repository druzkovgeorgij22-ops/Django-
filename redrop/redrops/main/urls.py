from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('product/<int:product_id>/', views.product_detail, name='product_detail'),
    path('cart/', views.cart, name='cart'),
    path('cart_to_add/<int:product_id>/', views.cart_to_add, name='cart_to_add'),
    path('delete-cart/<int:product_id>/', views.delete_cart, name='delete_cart'),
    path('contacts/', views.contactss, name='contactss'),
    path('botton_add/<int:product_id>/', views.botton_add, name='botton_add'),
    path('botton_odd/<int:product_id>/', views.botton_odd, name='botton_odd'),
    path('category/<int:category_id>/', views.category, name='category'),
    path('save/', views.save, name='save'),
    path('add_save/<int:product_id>/', views.add_save, name='add_save')
    


]