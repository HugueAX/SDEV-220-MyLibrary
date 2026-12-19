from django.shortcuts import render
from django.utils import timezone
from .models import Book

# Create your views here.
def book_list(request):
    books = Book.objects.all().order_by('author')
    return render(request, 'library/book_list.html', {'books': books})