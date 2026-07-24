from django.shortcuts import render,redirect
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.models import User, auth
from .models import Student
from django.contrib.auth.decorators import login_required

# Create your views here.

def index(request):
    return render(request,"index.html")

def about(request):
    return render(request,"about.html")

@login_required(login_url='login')
def AdminHome(request):
    return render(request,"AdminHome.html")

def Contact(request):
    return render(request,"Contact.html")


def login(request):
    error=""
    if request.method=="POST":
        u=request.POST['email']
        p=request.POST['Password']

        #admin login FIRST
        admin=auth.authenticate(username=u,password=p)
        if admin is not None and admin.is_staff:
            auth.login(request,admin)
            return redirect('AdminHome')

        #student login SECOND
        try:
            stu=Student.objects.get(username=u,password=p)
            request.session['student_id']=stu.id
            return redirect("student_home")
        except (Student.DoesNotExist, Student.MultipleObjectsReturned):
            pass

        error="yes"

    return render(request,"login.html",{"error":error})

@login_required(login_url='login')

def Add_student(request):
    error=""
    if request.method == "POST":
        n=request.POST['name']
        e=request.POST['email']
        un=request.POST['username']
        pw=request.POST['password']
        c=request.POST['college']
        ct=request.POST['city']
        a=request.POST['jdate']
        tf=request.POST['tfee']
        pf=request.POST['pfee']
        lf=request.POST['lfee']
        ph=request.POST['phone']
        tech=request.POST['technology']
        img=request.FILES['img']
        try:
            Student.objects.create(name=n,email=e,username=un,password=pw,college=c,city=ct,jdate=a,tfee=tf, pfee=pf,lfee=lf,phone=ph,technology=tech,img=img)
                                  
            error="no"
        except:
            error="yes"
    d={"error":error} 
    return render(request,"Add_student.html",d)

def view_stu(request):
    data=Student.objects.all()
    d={'data':data}
    return render(request,"view_students.html",d)

def edit_stu(request,id):
    data=Student.objects.get(id=id)
    error=""
    if request.method == "POST":
        n=request.POST['fname']
        e=request.POST['email']
        c=request.POST['college']
        city=request.POST['city']  
        jd=request.POST['jdate']
        tf=request.POST['tfee']
        pf=request.POST['pfee']
        lf=request.POST['lfee']
        ph=request.POST['phone']
        tech=request.POST['technology']

        #update data
        data.name=n,email=e,college=c,city=city,jdate=jd,tfee=tf,pfee=pf,lfee=lf,phone=ph,technology=tech
        #like this..you can try..ok

    return render(request,"edit_student.html",{"data":data})

def feedback(request):
    error=""
    if request.method == "POST":
        n=request.POST['name']
        e=request.POST['email']
        m=request.POST['message']
        try:
            Student.objects.create(name=n,email=e,message=m)
                                  
            error="no"
        except:
            error="yes"
    d={"error":error} 
    return render(request,"feedback.html",d)

def del_stu(request,id):
    data=Student.objects.get(id=id)
    data.delete()
    return redirect("view_students")

def search_student(request):
    return render(request,"search_stu.html")

def search_records(request):
    n=request.POST['sname']
    data=Student.object.filter(name__icontains=n)
    d={"data":data}
    return render(request,"view_students.html",d)

def admin_logout(request):
    logout(request)
    return redirect('login')

def change_password(request):
    return render(request,"change_password.html")

def update_password(request):
    op=request.POST['old_password']
    np=request.POST['new_password']
    user=request.user
    if not user.check_password(op):
        return redirect('change password')
    user.set_password(np)
    user.save()
    return redirect('login')

def student_home(request):
    if 'student_id' not in request.session:
        return redirect('login')
    sid=request.session['student_id']
    stu=Student.objects.get(id=sid)
    return render(request,"student_home.html",{'student':stu})

def edit_profile(request,id):
    if 'student_id' not in request.session:
        return redirect('login')
    sid=request.session['student_id']
    stu=Student.objects.get(id=sid)
    d={"student":stu}

    #firstly get data from user input
    data=Student.objects.get(id=id)
    if request.method =="POST":
        n=request.POST['fname']
        e=request.POST['email']
        c=request.POST['city']
        p=request.POST['phone']

        data.fname=n,email=e,city=c,phone=p

        #now you save can save data on  model you can se code edit_student

    return render(request,"edit_profile.html",d)






    



