from django.urls import path 
from . import views
from .views import CourseDetailView,CreateCourseView,EditCourseView,delete_course,profile_view,logout_view
from .views import (
                    home_view, signupview, LoginView, DashboardView, 
    ForgetPasswordView, verify_otpView, reset_passwordView,AddStudentView, StudentListView

)

urlpatterns = [
    # path('', home_view, name='home'),                 
             # root `/` goes to home
     path('', home_view, name='home'),
    path('signup/', signupview.as_view(), name='signup'),
    path('login/', LoginView.as_view(), name='login'),
    path('dashboard/', DashboardView.as_view(), name='dashboard'),
    path('courses/<int:id>/', CourseDetailView.as_view(), name='course_detail'),
  
     path('courses/edit/<int:id>/', EditCourseView.as_view(), name='edit_course'),
    path('courses/delete/<int:id>/', delete_course, name='delete_course'),
     path('courses/', views.course_list, name='course_list'),
    path('courses/create/', CreateCourseView.as_view(), name='create_course'),
    
    
    path('forget/', ForgetPasswordView.as_view(), name='forget'),
    path('verify_otp/', verify_otpView.as_view(), name='verify_otp'),
    path('reset_password/<int:id>/', reset_passwordView.as_view(), name='reset_password'),
    path('profile/', profile_view, name='profile'),
    path('logout/', logout_view, name='logout'),
    path('add-student/', AddStudentView.as_view(), name='add_student'),
    path('student-list/', StudentListView.as_view(), name='student_list'),
    path('students/delete/<int:student_id>/', views.delete_student, name='delete_student'),
]
     

