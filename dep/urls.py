from django.urls import path
from . import views

urlpatterns = [
    # Flow
    path('book-table/', views.book_table, name='book_table'),
    path('menu/', views.menu, name='menu'),
    path('add-to-cart/<int:meal_id>/', views.add_to_cart, name='add_to_cart'),
    path('update_cart/', views.update_cart, name='update_cart'),
    path('cart/', views.cart_view, name='cart_view'),
    path('confirm/', views.confirm_booking, name='confirm_booking'),
    
    # CRUD Operations for Bookings
    path('my-bookings/', views.my_bookings, name='my_bookings'),
    path('edit-booking/<int:booking_id>/', views.edit_booking, name='edit_booking'),
    path('cancel-booking/<int:booking_id>/', views.cancel_booking, name='cancel_booking'),
]
