from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)

    class Meta:
        verbose_name_plural = "categories"

    def __str__(self):
        return self.name


class Pet(models.Model):
    STATUS_CHOICES = [
        ("available", "Available"),
        ("pending", "Pending"),
        ("sold", "Sold"),
    ]

    name = models.CharField(max_length=200)
    category = models.ForeignKey(
        Category, on_delete=models.SET_NULL, null=True, blank=True, related_name="pets"
    )
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="available")
    age = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.status})"
