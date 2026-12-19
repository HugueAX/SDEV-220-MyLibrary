from django.conf import settings
from django.db import models
from django.utils import timezone

class Book(models.Model):
    author = models.CharField(max_length=50)
    title = models.CharField(max_length=50)
    book_id = models.CharField(max_length=13, unique=True, primary_key=True)
    status = models.CharField(max_length=50, default="Available")

    def display_details(self):
        return f"{self.title} by {self.author} (ID: {self.book_id}) - {self.status}"

    def update_status(self, new_status):
        self.status = new_status
        self.save()

    def __str__(self):
        return self.title


class Member(models.Model):
    name = models.CharField(max_length=50)

    def loan_book(self, book):
        if book.status == "Available":
            Loan.objects.create(borrower=self, book=book)
            book.update_status("Checked Out")
            return True
        return False

    def return_book(self, book):
        loan = Loan.objects.filter(borrower=self, book=book).first()
        if loan:
            loan.delete()
            book.update_status("Available")
            return True
        return False

    def __str__(self):
        return self.name


class Loan(models.Model):
    borrower = models.ForeignKey(Member, on_delete=models.CASCADE)
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    loan_date = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.book.title} loaned to {self.borrower.name}"