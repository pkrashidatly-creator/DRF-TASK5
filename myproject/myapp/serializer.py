from rest_framework import serializers
from .models import Student, Course, Enrollment


class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = '__all__'


class EnrollmentSerializer(serializers.ModelSerializer):
    course = CourseSerializer(read_only=True)

    class Meta:
        model = Enrollment
        fields = ['id', 'course']


class StudentSerializer(serializers.ModelSerializer):
    enrollments = serializers.SerializerMethodField()

    class Meta:
        model = Student
        fields = ['id', 'name', 'age', 'profile_image', 'enrollments']

    def get_enrollments(self, obj):
        enrollments = Enrollment.objects.filter(student=obj)
        return EnrollmentSerializer(enrollments, many=True).data