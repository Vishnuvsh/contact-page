from django.db import models

# Create your models here.

class ContactPage(models.Model):
    full_name = models.CharField(max_length=500)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    country = models.CharField(max_length=50,blank=True)
    city = models.CharField(max_length=50,blank=True)
    
    SUBJECT_CHOICES = [
        ("general", "General Enquiry"),
        ("package", "Tour Packages"),
        ("hotel", "Accommodation"),
        ("transport", "Transportation"),
        ("houseboat", "Houseboat Booking"),
        ("complaint", "Complaint / Feedback"),
    ]
    subject = models.CharField(max_length=50, choices= SUBJECT_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)
    message = models.TextField()
    
    def __str__(self):
        return self.full_name