from django.db import models

# Create your models here.
class Book(models.Model):
    title = models.CharField(max_length=255)
    published_date = models.DateField()
    isbn = models.CharField(max_length=13, unique=True, null=True, blank=True)
    author = models.ForeignKey('Author', on_delete=models.CASCADE)
    genre = models.ForeignKey('Genre', on_delete=models.CASCADE)
    publisher = models.ForeignKey('Publisher', on_delete=models.CASCADE, null=True, blank=True)
    page_count = models.IntegerField()
    description = models.TextField()
    cover_image = models.CharField(max_length=255, null=True, blank=True)

    def __str__(self):
        return self.title

class Author(models.Model):
    author_name = models.CharField(max_length=255)
    
    def __str__(self):
        return self.author_name

class Genre(models.Model):
    genre_name = models.CharField(max_length=255)

    def __str__(self):
        return self.genre_name

class Publisher(models.Model):
    publisher_name = models.CharField(max_length=255)

    def __str__(self):
        return self.publisher_name