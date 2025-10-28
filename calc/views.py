from django.shortcuts import render,redirect
from django.views.generic import View
from django.http import HttpResponse
from .models import * #here all model records importing 
from .forms import *

# Create your views here.

class Index(View):
    def get(self,request):
        return render(request,'index.html')
    
class Addition(View):
    def get(self,request):
        return render(request,'add.html') 
    
    def post(self,request):
        n1=int(request.POST.get('num1'))
        n2=int(request.POST.get('num2'))
        # return HttpResponse(n1+n2)  
        ans=n1+n2
        #this orm save the data into the table
        Add_model.objects.create(num1=n1,num2=n2,Answer=ans) 

        return render(request,'add.html',{'ans':ans,'num1':n1,'num2':n2}) 
      
        #after return code not work
    
    # {'ans':ans,'num1':n1,'num2':n2} used to display i/p in the box  

class Subtraction(View):
    def get(self,request):
        return render(request,'sub.html') 
      
    def post(self,request):
         n1=int(request.POST.get('num1'))
         n2=int(request.POST.get('num2')) 
         ans=n1-n2
         Sub_model.objects.create(num1=n1,num2=n2,Answer=ans)
         return render(request,'sub.html',{'ans':ans,'num1':n1,'num2':n2})
            

class Multiply(View):
    def get(self,request):
        return render(request,'multiply.html')  
    
    def post(self,request):
         n1=int(request.POST.get('num1'))
         n2=int(request.POST.get('num2')) 
         ans=n1*n2
         Multiply_model.objects.create(num1=n1,num2=n2,Answer=ans)
         return render(request,'multiply.html',{'ans':ans,'num1':n1,'num2':n2}) 

    

class Division(View):
    def get(self,request):
        return render(request,'div.html')  
    def post(self,request):
         n1=int(request.POST.get('num1'))  #use name used in template value stored 
         n2=int(request.POST.get('num2')) 
         ans=n1/n2
         #div_model is used to store data into the table
         Div_model.objects.create(num1=n1,num2=n2,Answer=ans)   #use column_names used in model.py
         return render(request,'div.html',{'ans':ans,'num1':n1,'num2':n2}) #passing into html page frontend

         
# python --->template

# context: same as dict 

class Area_triangle(View):
    def get(self,request):
        return render(request,'area_triangle.html')
    def post(self,request):
         h1=int(request.POST.get('numh'))
         b1=int(request.POST.get('numb'))
         ans=1/2*h1*b1
         Area_triangle_model.objects.create(numh=h1,numb=b1,Answer=ans)
         return render(request,'area_triangle.html',{'ans':ans,'numh':h1,'numb':b1}) 
    

class Area_circle(View):
    def get(self,request):
        return render(request,'area_circle.html')
    def post(self,request):
         r1=int(request.POST.get('num1'))
         ans=3.14*r1**2
         Area_circle_model.objects.create(num1=r1,Answer=ans)
         return render(request,'area_circle.html',{'ans':ans,'num1':r1})
    



