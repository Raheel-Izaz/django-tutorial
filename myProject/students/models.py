from django.db import models

# Create your models here.


class Student(models.Model):
    name = models.CharField(max_length=10)
    email = models.EmailField(max_length=254, unique=True)
    DOA = models.DateField()

    def __str__(self):
        # return f"{self.name} {self.email} {self.DOA}"
        return self.name
