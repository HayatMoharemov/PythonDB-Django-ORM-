from django.db import models

class Book(models.Model):
    title = models.CharField(max_length=50)
    author = models.CharField(max_length=100)
    genre = models.CharField(max_length=20)
    published_date = models.DateField()
    is_available = models.BooleanField(default=True)

class Member(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField()
    phone = models.CharField(max_length=20)

class Borrow(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    member = models.ForeignKey(Member, on_delete=models.CASCADE)
    borrow_date = models.DateField()
    return_date = models.DateField()

    def save(self, *args, **kwargs):
        if not self.pk:
            self.book.is_available = False
            self.book.save()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.book} borrowed by {self.member} from {self.borrow_date} to {self.return_date}"

