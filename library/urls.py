from django.urls import path
from . import views

urlpatterns = [
    path('', views.book_list, name='book_list'),
    path('book/new/', views.book_new, name='book_new'),
    path('book/<str:pk>/', views.book_detail, name='book_detail'),
    path('book/<str:pk>/edit/', views.book_edit, name='book_edit'),
]