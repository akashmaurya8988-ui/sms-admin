from django.db import models

class Student(models.Model):

    GENDER_CHOICES = (
        ('Male', 'Male'),
        ('Female', 'Female'),
    )

    CLASS_CHOICES = (
        ('10th', '10th'),
        ('11th', '11th'),
        ('12th', '12th'),
    )

    full_name = models.CharField(max_length=200)

    email = models.EmailField(unique=True)

    phone = models.CharField(max_length=15)

    roll_number = models.CharField(max_length=50)

    class_name = models.CharField(
        max_length=20,
        choices=CLASS_CHOICES
    )

    gender = models.CharField(
        max_length=10,
        choices=GENDER_CHOICES
    )

    dob = models.DateField()

    profile_pic = models.ImageField(
        upload_to='students/',
        null=True,
        blank=True
    )

    address = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.full_name
