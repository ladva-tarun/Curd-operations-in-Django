from django.shortcuts import render,redirect
from .models import Employee


# Create your views here.
def index(request):
    return render(request,'index.html')
 
 
def add_employee(request):
    if request.method == "POST":
        Employee.objects.create(
            Name=request.POST['Name'],
            Age=request.POST['Age'],
            Email=request.POST['Email'],
            Department=request.POST['Department'],
            Salary=request.POST['Salary']
        )
    return render(request, 'add_employee.html')

def view_employee(request):
    e = Employee.objects.all().values()
    return render(request, 'view_employee.html', {'e': e}) 

def update_employee(request,id):

    e=Employee.objects.get(id=id)
    if request.method == "POST":
            Name=request.POST['Name']
            Age=request.POST['Age']
            Email=request.POST['Email']
            Department=request.POST['Department']
            Salary=request.POST['Salary']
       
            e.Name=Name
            e.Age=Age
            e.Email=Email
            e.Department=Department
            e.Salary=Salary
            e.save()
            return redirect("/view_employee")
 
    return render(request,'update_employee.html', {'e': e})


def delete_employee(request,id):
     e=Employee.objects.get(id=id)
     e.delete()
     return redirect('/view_employee')


def about_us(request):
    return render(request, 'about_us.html')

def contact_us(request):
    return render(request, 'contact_us.html')