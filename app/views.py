from django.shortcuts import redirect,render
from app.models import Employee
from app.forms import EmployeeForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
# Create your views here.
@login_required
def abc(request):
    employees=Employee.objects.all()
    return render(request,'app/home1.html',{'employees':employees})
def employee_details(request,id):
    employee=Employee.objects.get(id=id)
    return render(request,'app/employee.html',{'employee':employee})
def add_employee(request):
    if request.method=='POST':
        form=EmployeeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('success')
    else:
        form=EmployeeForm()
    return render(request,'app/add_employee.html',{'form':form})
def success(request):
    return render(request,'app/success.html')
def register(request):
    if request.method=='POST':
        form=UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form=UserCreationForm()
    return render(request,'app/register.html',{'form':form})



