from django.db import models

class Todo(models.Model):
    title = models.TextField(max_length=1000)
    completed = models.BooleanField(default=False)

    def __str__(self):
        return self.title
