from django.http import HttpResponse
from django.shortcuts import render
from django.template import loader
from .models import Book, Author

def helloworld(request):
    return HttpResponse("Hello world!")

def books(request):
    books = Book.objects.select_related('author').all()
    template = loader.get_template('all_books.html')
    context = {
        'books': books,
    }
    return render(request, 'all_books.html', context)

def book_details(request, book_id):
    book = Book.objects.select_related('author', 'genre', 'publisher').get(id=book_id)
    template = loader.get_template('book_details.html')
    return render(request, 'book_details.html', {'book': book})