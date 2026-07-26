Academic Portal LMS

Academic Portal LMS is a Django-based Learning Management System (LMS) developed during my internship as part of my learning experience. It demonstrates role-based authentication, user management, and an admin panel for managing academic resources.

 Features

- Role Selection (Admin, Faculty, Student)
- Django Authentication
- Django Admin Panel
- Faculty Login
- Student Login
- Attendance Record Management
- Course Management
- Course Enrollment Management
- Course Category Management
- Lesson Management
- Website Branding & Images Management
- Static Faculty Dashboard
- Static Student Dashboard

Tech Stack

- Python
- Django
- HTML
- CSS
- JavaScript
- SQLite3

Project Workflow

1. Create a Django superuser:
   ```bash
   python manage.py createsuperuser
   ```

2. Run the server:
   ```bash
   python manage.py runserver
   ```

3. Login as **Admin** using the superuser credentials.

4. Manage:
   - Faculty & Student Accounts
   - Courses
   - Course Categories
   - Enrollments
   - Lessons
   - Attendance Records
   - Website Branding

5. Faculty and Student users can log in using the credentials created by the Admin.

6. Faculty and Student are redirected to their respective static dashboards.

My Contribution

- Implemented role-based authentication using Django.
- Developed the Role Selection interface.
- Configured the Django Admin Panel.
- Implemented management modules for courses, enrollments, lessons, and attendance.
- Developed the static Faculty and Student dashboards.

Acknowledgements

Developed during my internship with guidance from my internship mentor and support from Django documentation, GitHub Copilot, ChatGPT, and Google for learning and research.
