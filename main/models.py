from django.db import models


class Author(models.Model):
    name = models.CharField(max_length=100)
    birth_year = models.IntegerField()

    def __str__(self):
        return self.name


class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.ForeignKey(Author, on_delete=models.CASCADE, related_name='books')
    price = models.FloatField()
    stock = models.IntegerField()

    def __str__(self):
        return self.title


class Customer(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()

    def __str__(self):
        return self.name


class Order(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='orders')
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='orders')
    quantity = models.IntegerField()

    def __str__(self):
        return f"{self.customer.name} - {self.book.title} ({self.quantity} dona)"

class Telefon(models.Model):
    nomi = models.CharField(max_length=245)
    rusumi = models.CharField(max_length=245)
    hotira = models.CharField(max_length=245)
    operativka = models.CharField(max_length=245)

    def __str__(self):
        return self.nomi
