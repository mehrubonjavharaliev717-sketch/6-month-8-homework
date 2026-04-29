from django.shortcuts import render, redirect
from django.http import HttpResponse, HttpRequest

from .models import Category, Book
from .forms import BookForm


def home(request):
    categories = Category.objects.all()
    books = Book.objects.all()
    context = {
        'categories': categories,
        'books': books,
        'title': "Kitoblar olami"
    }
    return render(request, 'main/index.html', context)


def book_detail(request, book_id):
    book = Book.objects.get(id=book_id)
    categories = Category.objects.all()
    context = {
        'book': book,
        'categories': categories
    }
    return render(request, 'main/detail.html', context)


def book_by_category(request, category_id):
    categories = Category.objects.all()
    category = Category.objects.get(id=category_id)
    books = Book.objects.filter(category=category)

    context = {
        'categories': categories,
        'books': books,
        'title': category.name
    }
    return render(request, 'main/index.html', context)


def add_book(request: HttpRequest):
    if request.method == 'POST':
        form = BookForm(data=request.POST, files=request.FILES)
        if form.is_valid():
            book = form.save()
            return redirect('detail', book_id=book.pk)
    form = BookForm()
    context = {
        'form': form
    }
    return render(request, 'main/add_book.html', context)