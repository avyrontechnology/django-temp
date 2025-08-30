from django.db import models

class Lead(models.Model):
    id = models.AutoField(primary_key=True)
    full_name = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=100)
    city = models.IntegerField(blank=True,null=True)
    state = models.IntegerField(blank=True,null=True)
    college = models.IntegerField(blank=True,null=True)
    course = models.IntegerField(blank=True,null=True)
    visit_count = models.IntegerField(blank=True,null=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


    def __str__(self):
        return f"Id:{self.id}: {self.full_name}"