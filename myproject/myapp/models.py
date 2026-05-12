from django.db import models


class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    profile_image = models.ImageField(upload_to='students/', null=True, blank=True)

    def __str__(self):
        return self.name


class Course(models.Model):
    title = models.CharField(max_length=100)

    def __str__(self):
        return self.title


class Enrollment(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.student.name} - {self.course.title}"