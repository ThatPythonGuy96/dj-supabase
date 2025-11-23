from django.db import models

class Book(models.Model):
    title = models.CharField(max_length=40)
    thumbnail = models.ImageField(upload_to='books')
    created = models.DateTimeField(auto_now=True)
