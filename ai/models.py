from django.db import models

# Create your models here.
class AiQuery(models.Model):
    user = models.TextField()
    query_text = models.TextField()
    response = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.query_text[:50]  # Return first 50 characters of the query text
