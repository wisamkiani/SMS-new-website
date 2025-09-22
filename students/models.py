from django.db import models
from django.contrib.auth.models import User
from django.conf import settings



from django.contrib.auth.models import AbstractUser, Group, Permission

class user(AbstractUser):
    otp = models.CharField(max_length=155, null=True, blank=True)
    pass
    groups = models.ManyToManyField(
        Group,
        related_name='student_users',
        blank=True,
        help_text='The groups this user belongs to',
        verbose_name='groups',
        related_query_name='student_user',
    )
    user_permissions = models.ManyToManyField(
        Permission,
        related_name='student_users',
        blank = True,
        help_text='Specific permissions for this user.',
        verbose_name='user permissions',
        related_query_name='student_user',
        )
    

class Course(models.Model):
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='course_images/', null=True, blank=True)
    

    duration = models.CharField(max_length=50, blank=True)
    level = models.CharField(
        max_length=20,
        choices=[
            ('beginner', 'Beginner'),
            ('intermediate', 'Intermediate'),
            ('advanced', 'Advanced'),
        ],
        default='beginner'
    )
    teacher_name = models.CharField(max_length=255, blank=True)
    academy = models.CharField(max_length=255, blank=True)
    duration = models.CharField(max_length=50, blank=True)
    category = models.CharField(max_length=100, blank=True)
    price = models.DecimalField(max_digits=8, decimal_places=2, null=True, blank=True)
    published_date = models.DateField(null=True, blank=True)


    def __str__(self):
        return self.title
    
class Student(models.Model):
    name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15, blank=True)
    course_name = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return self.name
