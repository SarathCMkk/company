from django.db import models

class Employees(models.Model):
    empid=models.IntegerField()
    employeename=models.CharField(max_length=200)
    department=models.CharField(max_length=200)
    salary=models.IntegerField()
    designation=models.CharField(max_length=200)
    image=models.ImageField(upload_to='employee',null=True,blank=True)
    def __str__(self):
        return self.employeename