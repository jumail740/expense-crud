from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class Expense(models.Model):
    category_choices=[
        ('food','food'),
        ('bill','bill'),
        ('dress','dress'),
        ('electronics','electronics'),
        
        
        
    ]
    user=models.ForeignKey(User,models.CASCADE)
    title=models.CharField(max_length=100)
    description=models.CharField(max_length=200)
    amount=models.FloatField()
    category=models.CharField(max_length=200,choices=category_choices)
    date=models.DateField()
    createdAt=models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.title