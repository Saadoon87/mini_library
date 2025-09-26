from django.urls import path
from .import views

urlpatterns = [
    path('library/', views.book_list_view, name='all'),
    path('library/<int:book_id>',
         views.book_detail_view, name='details'),
    path('library/<int:book_id>/borrow',
         views.borrow_book_view, name='borrow'),
    path('library/<int:book_id>/return',
         views.return_book_view, name='return')
]
