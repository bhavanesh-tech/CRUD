from django.db import models

class Student(models.Model):
    YEAR_CHOICES = [
        ("I Year", "I Year"),
        ("II Year", "II Year"),
        ("III Year", "III Year"),
        ("IV Year", "IV Year"),
    ]

    register_number = models.CharField(max_length=20, unique=True)
    full_name = models.CharField(max_length=100)
    email = models.EmailField()
    department = models.CharField(max_length=100)
    year = models.CharField(max_length=10, choices=YEAR_CHOICES)
    phone = models.CharField(max_length=15)

    class Meta:
        ordering = ["register_number"]

    def __str__(self):
        return f"{self.register_number} - {self.full_name}"
