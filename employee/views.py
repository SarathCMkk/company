from django.shortcuts import render,redirect
from employee.models import Employees
from django.views import View
from employee.forms import EmployeesForm
from django.db.models import Q

class Home(View):
    def get(self, request):
        return render(request,'home.html')

class AddEmp(View):
    def get(self,request):
        form_instance=EmployeesForm()
        context={'form':form_instance}
        return render(request,'addemp.html',context)
    def post(self,request):
        form_instance=EmployeesForm(request.POST,request.FILES)
        if form_instance.is_valid():
            form_instance.save()
            return redirect('home')

class ViewEmp(View):
    def get(self, request):
        e=Employees.objects.all()
        context={'employee':e}
        return render(request,'employeeslist.html',context)

class EmpDetails(View):
    def get(self, request,i):
        e=Employees.objects.get(id=i)
        context={'employee':e}
        return render(request,'employeedetail.html',context)

class UpdateEmp(View):
    def post(self,request,i):
        e=Employees.objects.get(id=i)
        form_instance=EmployeesForm(request.POST,request.FILES,instance=e)
        if form_instance.is_valid():
            form_instance.save()
            return redirect('home')

    def get(self,request,i):
        e=Employees.objects.get(id=i)
        form_instance=EmployeesForm(instance=e)
        context={'form':form_instance}
        return render(request,'edit.html',context)

class DeleteEmp(View):
    def get(self,request,i):
        e=Employees.objects.get(id=i)
        e.delete()
        return redirect('home')

class SearchView(View):
    def get(self, request):
        query=request.GET['q']
        e=Employees.objects.filter(Q(employeename__contains=query) |
                              Q(empid__contains=query) |
                              Q(department__contains=query) |
                              Q(designation__contains=query))
        context={'employee':e}
        return render(request, 'search.html',context)