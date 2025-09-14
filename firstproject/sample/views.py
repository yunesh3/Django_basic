
from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

# without using templates

# def home(request):   
#     return HttpResponse("hello world")

def login(request):
    return HttpResponse("I am login page")  # we can pass only one argument,

def palindrome(request):
    s=request.GET.get('name')
    if s!=None:
        if s==s[::-1]:
            return HttpResponse("<h1 style=color:red;background-color:black;text-align:center;>PALINDROME</h1>")
        else:
            return HttpResponse("<h1 style=color:green;background-color:orange;> not a palindrome</h1>")
    else:
        return HttpResponse("check the variable") 

def displayTwoVariable(request):
    a=request.GET.get("empname")            
    b=request.GET.get("age")
    return HttpResponse(f'Employee name:{a}<br>Age:{b}')  #[In searchengine=> '?'=>it used to separate urls and variable, '&&'=>it used to add more than one variable

def demoanchor(request):
    return render(request,'demo_anchor.html')
def hello(request):
    return HttpResponse("HELLO")
def hi(request):
    return HttpResponse("HIII")
def good(request):
    return HttpResponse("YOUR ARE GOD")



#With Templates
def home(request):
    return render(request,'home.html')

def login(request):
    name=request.GET.get('name')
    password=request.GET.get('password')
    confirm_pas=request.GET.get('confirm_password')
    return render(request,'login.html',{'u_n':name,'p':password,'c_p':confirm_pas})

def signup(request):
    return render(request,'signup.html')

#signup page
from datetime import date
def display(request):
    stu_name=request.GET.get('stu_name')
    name=request.GET.get('name')
    password=request.GET.get('password')
    confirm_pas=request.GET.get('confirm_password')
    if password==confirm_pas:
        u_count=0
        l_count=0
        n_count=0
        s_count=0
        if len(password)>=8:
            for i in password:
                if i.isupper():
                    u_count+=1
                elif i.islower():
                    l_count+=1
                elif i.isdigit():
                    n_count+=1
                else:
                    s_count+=1
        else:
            return render(request,'signup.html')

    dob=request.GET.get('dob')
    d=dob[:4]
    c_year=date.today().year
    age=c_year-int(d)
    if age>=18 and u_count>0 and n_count>0 and l_count>0 and s_count>0 and name[-10:]=='@gmail.com':
        return render(request,'display.html',{'sname':stu_name,'u_n':name,'p':password,'c_p':confirm_pas,'age':age})
    else:
        return render(request,'signup.html')

# JINJA TAGS:
#  -This are the independent tags which are not belongs to either python or html
#  -Jinja tags help has to write python code inside the html file
#  Syntax:
#     1.{{ }}->VARIABLE
#         -it is used to represent the given characters are variable
#     2.{% %}->CONDITIONAL AND LOOPING
