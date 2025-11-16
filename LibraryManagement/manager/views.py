from typing import List

from django.shortcuts import render, redirect

from manager.models import Book


def book_list_view():
    return Book.objects.all()

def book_create_view(book: List[Book]):
    Book.objects.all().create()

def book_update_view(request, book_id):
    if request.method == 'POST':
        Book.objects.filter(id=book_id).update(
            title = request.POST.get('title'),
            author = request.POST.get('author'),
            genre = request.POST.get('genre'),
            published_date = request.POST.get('published_date'),
        )
        return redirect('books:list')