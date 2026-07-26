from django.contrib import admin

from .models import (
    AttendanceRecord,
    CourseCategory,
    CourseEnrollment,
    Course,
    Lesson,
    SiteBranding,
    WebsiteImage,
)

admin.site.site_header = 'CUSTUM_ADMIN'
admin.site.site_title = 'CUSTUM_ADMIN'
admin.site.index_title = 'CUSTUM_ADMIN Dashboard'


@admin.register(AttendanceRecord)
class AttendanceRecordAdmin(admin.ModelAdmin):
    list_display = ('student', 'course', 'attendance_date', 'source', 'marked_at')
    list_filter = ('attendance_date', 'source', 'course')
    search_fields = ('student__username', 'course__title')


@admin.register(CourseCategory)
class CourseCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'created_at')
    search_fields = ('name',)


@admin.register(CourseEnrollment)
class CourseEnrollmentAdmin(admin.ModelAdmin):
    list_display = ('student', 'course', 'enrolled_at')
    list_filter = ('course', 'student')
    search_fields = ('student__username', 'course__title')


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'level', 'is_active', 'created_at', 'created_by')
    list_filter = ('category', 'level', 'is_active')
    search_fields = ('title', 'description')


@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ('title', 'course', 'visibility', 'created_at', 'created_by')
    list_filter = ('visibility', 'course')
    search_fields = ('title', 'description')


@admin.register(SiteBranding)
class SiteBrandingAdmin(admin.ModelAdmin):
    list_display = ('site_name', 'updated_at')


@admin.register(WebsiteImage)
class WebsiteImageAdmin(admin.ModelAdmin):
    list_display = ('title', 'page', 'is_active', 'created_at')
    list_filter = ('page', 'is_active')
    search_fields = ('title',)
