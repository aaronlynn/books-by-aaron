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