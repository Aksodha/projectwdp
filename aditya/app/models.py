from django.db import models


class Booking(models.Model):
    name = models.CharField(max_length=255)
    email = models.EmailField()
    datetime = models.CharField(max_length=100, help_text="Requested date and time as provided by the user")
    people = models.PositiveSmallIntegerField(default=1)
    message = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return f"{self.name} - {self.datetime}"
