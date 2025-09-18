from django.shortcuts import render, get_list_or_404, get_object_or_404, redirect
from .models import Book, BorrowRecord
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.shortcuts import render, redirect

# Create your views here.
def index(request):
    return render(request, 'library/index.html')

def book_list(request):
    books = Book.objects.all()
    return render(request, 'library/book_list.html', {"books": books})

def book_detail(request, pk):
    book = get_object_or_404(Book, pk=pk)
    return render(request, 'library/book_detail.html', {"book": book})

@login_required
def borrow_book(request, book_id):
    book = get_object_or_404(Book, pk=book_id)
    if book.copies_available > 0:
        BorrowRecord.objects.create(user=request.user, book=book)
        book.copies_available -= 1
        book.save()
    return redirect('my_books')

@login_required
def return_book(request, record_id):
    record = get_object_or_404(BorrowRecord, pk=record_id, user=request.user)
    if  record.status == "borrowed":
        record.status = "returned"
        record.return_date = timezone.now()
        record.save()

        record.book.copies_available += 1
        record.book.save()
        return redirect('my_books')

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('index')
    else:
        form = UserCreationForm()
    return render(request, 'library/register.html', {'form': form})

@login_required
def my_borrowed_books(request):
    records = BorrowRecord.objects.filter(user=request.user).order_by('-borrow_date')
    return render(request, 'library/my_borrowed_book.html', {'records': records})