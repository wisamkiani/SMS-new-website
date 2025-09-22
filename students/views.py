from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.views import View
from django.contrib.auth.hashers import make_password
from django.contrib.auth import login
from django.contrib.auth.models import User
from django.contrib.auth import get_user_model
User = get_user_model()
from django.core.mail import send_mail
import random
from .models import Course
from django.contrib.auth import logout
from django.contrib.auth.mixins import LoginRequiredMixin  # This is the correct import
from .models import Student
from django.contrib.auth.mixins import UserPassesTestMixin, LoginRequiredMixin
from django.http import HttpResponseForbidden
from django.contrib.auth import authenticate, login





def home_view(request):
    courses = Course.objects.all()
    return render(request, 'home.html', {'courses': courses})

def view(request):
     return HttpResponse("Welcome to students page")


class signupview(View):
    def get(self, request):
        return render(request, 'signup.html')

    def post(self, request):
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        first_name = request.POST.get('firstname')
        print(username, email, password)

        if username and email and password:
            user=User.objects.create(
                username=username,
                email=email,
                first_name = first_name,
            )
            passwordsssss = make_password(password)
            user.password = passwordsssss
            user.save()
            return redirect('login')
        


class LoginView(View):
    def get(self, request):
        return render(request, 'login.html')

    def post(self, request):
        username = request.POST.get('username')
        password = request.POST.get('password')
        print(username,password)
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            return render(request, 'login.html', {'error': 'Invalid credentials'})

            

class DashboardView(LoginRequiredMixin, View):
    login_url = '/login/'  # Optional: Redirects to your login URL
    redirect_field_name = 'next'  # Optional: default behavior

    def get(self, request):
        courses = Course.objects.filter(author=request.user)
        context = {
            'courses': courses
        }
        return render(request, 'dashboard.html', context)
    

class CourseDetailView(View):
    def get(self, request, *args, **kwargs):
        id = kwargs.get('id')
        print(id)

        course = Course.objects.filter(id=id).first()
        context = {
            'course': course
        }
        return render(request, 'course_detail.html', context)
    
    
class CreateCourseView(View):
    def get(self, request):
        return render(request, 'create_course.html')

    def post(self, request):
        title = request.POST.get('title')
        description = request.POST.get('description')
        image = request.FILES.get('image')  # note: field name changed to "image" in your form

        # Optional: You can add validation here

        Course.objects.create(
            title=title,
            description=description,
            image=image,
            author=request.user  # if your Course model has an author field
        )
        return redirect('dashboard')  # or any page you want to redirect to
    
# class EditCourseView(View):
#     def get(self, request, *args, **kwargs):
#         id = kwargs.get('id')
#         course = Course.objects.filter(id=id).first()
#         context = {
#             'course': course
#         }
#         return render(request, 'edit_course.html', context)
  
#     def post(self, request, *args, **kwargs):
#         id = kwargs.get('id')
#         title = request.POST.get('title')
#         description = request.POST.get('description')
#         duration = request.POST.get('duration')  # new field
#         level = request.POST.get('level')        # new field
#         course_image = request.FILES.get('image')  # match your form's input name

#         course = Course.objects.filter(id=id).first()
#         if course:
#             course.title = title
#             course.description = description
#             course.duration = duration  # update duration
#             course.level = level        # update level
#             if course_image:
#                 course.image = course_image
#             course.save()

#         return redirect('dashboard')


class EditCourseView(View):
    def get(self, request, *args, **kwargs):
        id = kwargs.get('id')
        course = Course.objects.filter(id=id).first()
        return render(request, 'edit_course.html', {'course': course})

    def post(self, request, *args, **kwargs):
        id = kwargs.get('id')
        course = Course.objects.filter(id=id).first()

        if course:
         course.title = request.POST.get('title')
        course.description = request.POST.get('description')
        course.duration = request.POST.get('duration')      # <-- is this line present?
        course.teacher_name = request.POST.get('teacher_name')
        course.academy = request.POST.get('academy')
        course.category = request.POST.get('category')
        price = request.POST.get('price')
        course.price = float(price) if price else None
        published_date = request.POST.get('published_date')
        course.published_date = published_date if published_date else None


        course_image = request.FILES.get('image')
        if course_image:
                course.image = course_image

        course.save()

        return redirect('dashboard')


def delete_course(request, pk):
    course = get_object_or_404(Course, pk=pk)
    if course.user != request.user:
        return HttpResponseForbidden("You cannot delete this course.")
    course.delete()
    return redirect('course_list')

def course_list(request):
    courses = Course.objects.all()
    return render(request, 'course_list.html', {'courses': courses, 'user': request.user})




class ForgetPasswordView(View):
    def get(self, request, *args, **kwargs):
        return render(request,'forget.html' )


    def post(self, request,*args, **kwargs):
        email=request.POST.get('email')
        print(email, "email")
        if email:
            user = User.objects.filter(email=email).first()
            print(User)
        if User:

            opt = random.randint(10000,99999)
            message = f"Otp for your forget password is {opt}"
            send_mail(
            "forget password email",
                    message,
                    "stars@college",
                    [email]
            )
                
        if user:
            user.otp = opt
            user.save()
            print(opt)
            return redirect('verify_otp')
        
            
        return render(request, 'forget.html')
        
class verify_otpView(View):
    
     def get(self, request, *args, **kwargs):
            return render(request, 'verify_otp.html')
     
     def post(self, request, *args, **kwargs):
            verify_otp = request.POST.get('verify_otp')
            user=User.objects.filter(otp=verify_otp).first()
            if user:
                user.otp=""
                user.save()
                return redirect('reset_password', user.id)
            else:
             return render(request, 'verify_otp.html')
class reset_passwordView(View):
    def get(self, request,*args,**kwargs):
        id = kwargs.get("id")
        return render(request, 'reset_password.html', {'id':id})
    
    def post(self, request,*args, **kwargs):
        password = request.POST.get('password')
        conf_password = request.POST.get('confirm_password')
        id = kwargs.get("id")
        if password == conf_password:
                user=User.objects.filter(id=id).first()
                user.password = make_password(password)
                user.save()
                
                return redirect('login')
        
        
def profile_view(request):
    # The `request.user` object will be passed to the template by default
    return render(request, 'profile.html')

def logout_view(request):
    logout(request)
    return redirect('home')  # 


class AdminRequiredMixin(UserPassesTestMixin):
    def test_func(self):
        return self.request.user.is_superuser  # only admin allowed

# Add new student
class AddStudentView(LoginRequiredMixin, AdminRequiredMixin, View):
    def get(self, request):
        return render(request, 'add_student.html')

    def post(self, request):
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        course_name = request.POST.get('course_name')

        Student.objects.create(name=name, email=email, phone=phone, course_name=course_name)
        return redirect('dashboard')

# View student list

class StudentListView(LoginRequiredMixin, UserPassesTestMixin, View):
    def test_func(self):
        return self.request.user.is_staff  # or is_superuser

    def handle_no_permission(self):
        from django.shortcuts import redirect
        return redirect('login')

    def get(self, request):
        students = Student.objects.all()
        return render(request, 'student_list.html', {'students': students})

def delete_student(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    if request.method == 'POST':
        student.delete()
        return redirect('student_list')
    else:
        return redirect('student_list')  # or raise error/404 if needed
  




            
    
