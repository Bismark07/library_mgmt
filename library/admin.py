from django.contrib import admin
from .models import Category, Book, BorrowRecord

# Register your models here.
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("id", "name")
    search_fields = ("name",)

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "author", "isbn", "category", "copies_available", "created_at")
    search_fields = ("title", "author", "isbn")
    list_filter = ("category",)

@admin.register(BorrowRecord)
class BorrowRecordAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "book", "borrow_date", "return_date", "status")
    list_filter = ("status", "borrow_date")
    search_fields = ("user_username", "book_title")