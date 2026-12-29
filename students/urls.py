from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import StudentViewSet, student_list, delete_student, edit_student

router = DefaultRouter()
router.register('students', StudentViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('gui/', student_list, name='student_list'),
    path('delete/<int:student_id>/', delete_student, name='delete_student'),
    path('edit/<int:student_id>/', edit_student, name='edit_student'),
]