from django.shortcuts import render, redirect, HttpResponse
from .models import Book
# Create your views here.


def book_list_view(request):
    book = Book.objects.all()
    context = {"book": book}
    return render(request, 'library/viewall.html', context)


def book_detail_view(request, book_id):
    book = Book.objects.get(id=book_id)
    context = {"book": book}
    return render(request, 'library/viewdetails.html', context)


def borrow_book_view(request, book_id):
    book = Book.objects.get(id=book_id)
    if book.stock <= 0:
        return HttpResponse("No copies available")
    if request.method == "POST":
        book.stock = book.stock-1
        book.save()
        context = {"book": book}
    return render(request, 'library/viewdetails.html', context)


def return_book_view(request, book_id):
    book = Book.objects.get(id=book_id)
    if request.method == "POST":
        book.stock = book.stock+1
        book.save()
        context = {"book": book}
    return render(request, 'library/viewdetails.html', context)
