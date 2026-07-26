from django.conf import settings
from django.db import models


class SiteBranding(models.Model):
    site_name = models.CharField(default='School Of IT Skills', max_length=120)
    logo = models.ImageField(blank=True, null=True, upload_to='branding/logos/')
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Site Branding'
        verbose_name_plural = 'Site Branding'

    def __str__(self):
        return self.site_name


class WebsiteImage(models.Model):
    PAGE_CHOICES = [
        ('home', 'Home'),
        ('about', 'About'),
        ('course', 'Course'),
        ('testimonials', 'Testimonials'),
        ('contact', 'Contact'),
        ('global', 'Global'),
    ]

    title = models.CharField(max_length=120)
    image = models.ImageField(upload_to='website/images/')
    page = models.CharField(max_length=20, choices=PAGE_CHOICES, default='global')
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title


class CourseCategory(models.Model):
    name = models.CharField(max_length=120, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['name']
        verbose_name_plural = 'Course categories'

    def __str__(self):
        return self.name


class Course(models.Model):
    LEVEL_CHOICES = [
        ('beginner', 'Beginner'),
        ('intermediate', 'Intermediate'),
        ('advanced', 'Advanced'),
    ]

    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    level = models.CharField(max_length=20, choices=LEVEL_CHOICES, default='beginner')
    duration_hours = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)
    category = models.ForeignKey(
        CourseCategory,
        related_name='courses',
        on_delete=models.CASCADE,
    )
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        related_name='created_courses',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
    )

    class Meta:
        ordering = ['category__name', 'title']
        unique_together = ('category', 'title')

    def __str__(self):
        return self.title


class Lesson(models.Model):
    VISIBILITY_CHOICES = [
        ('public', 'Public'),
        ('private', 'Private'),
        ('draft', 'Draft'),
    ]

    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    lesson_file = models.FileField(upload_to='lessons/files/', blank=True, null=True)
    visibility = models.CharField(max_length=20, choices=VISIBILITY_CHOICES, default='public')
    created_at = models.DateTimeField(auto_now_add=True)
    course = models.ForeignKey(
        Course,
        related_name='lessons',
        on_delete=models.CASCADE,
    )
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        related_name='created_lessons',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
    )

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title


class CourseEnrollment(models.Model):
    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        related_name='enrollments',
        on_delete=models.CASCADE,
    )
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    enrolled_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('student', 'course')
        ordering = ['-enrolled_at']

    def __str__(self):
        return f'{self.student} -> {self.course}'


class AttendanceRecord(models.Model):
    SOURCE_CHOICES = [
        ('enroll', 'Enroll'),
        ('enter', 'Enter Course'),
    ]

    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        related_name='attendance_records',
        on_delete=models.CASCADE,
    )
    course = models.ForeignKey(
        Course,
        related_name='attendance_records',
        on_delete=models.CASCADE,
    )
    attendance_date = models.DateField()
    source = models.CharField(max_length=20, choices=SOURCE_CHOICES, default='enter')
    marked_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('student', 'course', 'attendance_date')
        ordering = ['-attendance_date', '-marked_at']

    def __str__(self):
        return f'{self.student} @ {self.course} ({self.attendance_date})'
