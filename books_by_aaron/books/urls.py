from django.urls import path
from . import views

urlpatterns = [
    path('helloworld/', views.helloworld, name='helloworld'),
    path('', views.books, name='home'),
    path('book/<int:book_id>/', views.book_details, name='book_details'),
    path('books/', views.books, name='books'),
]
