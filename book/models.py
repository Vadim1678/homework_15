from django.db import models

class Book(models.Model):
    title = models.CharField(max_length=255)
    author = models.CharField(max_length=255)
    description = models.TextField()
    price = models.DecimalField(max_digits=6, decimal_places=2)
    stock_count = models.IntegerField()
    published_date = models.DateField()
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.title} — {self.author}"

