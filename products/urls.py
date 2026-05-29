from django.http import HttpResponse
from django.urls import path
from . import views

urlpatterns = [
    path('view_products/', views.view_products, name='view_products'),
    path('delete_product/<int:id>', views.delete_product, name='delete_product'),
    path('view_edit_form/<int:id>', views.view_edit_form, name='view_edit_form'),
    path('edit_product/<int:id>', views.edit_product, name='edit_product'),
    path('add_product/', views.add_product, name='add_product'),
    path('view_form/', views.view_form, name='view_form'),
    path('success/', views.success_view, name='success'),  # Add this if using success.html

]