from django.urls import path

from .views import home, book_detail, book_by_category, add_book


urlpatterns = [
    path('', home, name='home'),
    path('books/<int:book_id>/', book_detail, name='detail'),
    path('books/add/', add_book, name='add_book'),
    path('categories/<int:category_id>/', book_by_category, name='book_by_category'),
]