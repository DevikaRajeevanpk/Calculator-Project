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
    

#display 
    
        
class Add_display_view(View):
    def get(self,request):
        data=Add_model.objects.all()   #fetchs all data from Add_model
        return render(request,'addview.html',{'data':data})  #context used to view backend datas in frontend
    

class Sub_display_view(View):
    def get(self,request):
        data=Sub_model.objects.all()
        return render(request,'subview.html',{'data':data})    
    
class Multiply_display_view(View):
    def get(self,request):
        data=Multiply_model.objects.all()
        return render(request,'multiplyview.html',{'data':data})
    
class div_display_view(View):
    def get(self,request):
        data=Div_model.objects.all()
        return render(request,'divview.html',{'data':data}) 

class Area_circle_display_view(View):
    def get(self,request):
        data=Area_circle_model.objects.all()
        return render(request,'circleview.html',{'data':data})          
    
class Area_triangle_view(View):
    def get(self,request):
        data=Area_triangle_model.objects.all()
        return render(request,'triangleview.html',{'data':data})    
    
class Add_delete_view(View): #id is passing
    def get(self,request,*args,**kwargs): #kwargs{id=2}
        id_data=kwargs.get('id') #id=2

        #model.objects.get(id=2).delete() 

        Add_model.objects.get(id=id_data).delete()  #.delete:delete from the db

        return redirect('/addview/')

class Sub_delete_view(View):
    def get(self,*args,**kwargs):
        id_data=kwargs.get('id')
        Sub_model.objects.get(id=id_data).delete()
        return redirect('/subview/')     
    
class multiply_delete_view(View):
    def get(self,*args,**kwargs):
        id_data=kwargs.get('id')
        Multiply_model.objects.get(id=id_data).delete()
        return redirect('/multiplyview/')
    
class employee_display_view(View):
    def get(self,request):
        data=employee_model.objects.all()
        return render(request,'employee.html',{'data':data})
    def post(self,request):
        n1=request.POST.get("emp_name")
        n2=int(request.POST.get('emp_phone'))
        n3=request.POST.get('emp_email')
        n4=float(request.POST.get('emp_salary'))
        return render(request,'employee.html',{'emp_name':n1,'emp_phone':n2,'emp_email':n3,'emp_salary':n4})
    
class film_create(View):
    def get(self,request,*args,**kwargs):
        form_instance=film_form()
        return render(request,'film.html',{'form':form_instance})
    
    def post(self,request):
        form_instance=film_form(request.POST) 
        if form_instance.is_valid():
            data=form_instance.cleaned_data 
            film_model.objects.create(**data) 
            return HttpResponse('Film added to database') 
        else:
            return HttpResponse('Failed') 
        
class display_film(View):
    def get(self,request,*args,**kwargs):
        data=film_model.objects.all()
        return render(request,'filmview.html',{'data':data})        

class film_detailview(View):
    def get(self,request,*args,**kwargs):
        id_data=kwargs.get(id)
        data=film_model.objects.get(id=id_data) 
        return render(request,'filmdetailview.html',{'data':data})



class film_update(View):
    def get(self,request,*args,**kwargs):
        id_data=kwargs.get('id')
        film_obj=film_model.objects.get(id=id_data) 

        film_dictionary={
            'fil_name':film_obj.film_name,
            'release_date':film_obj.release_date,
            'director':film_obj.director_name,

        }

        form_instance=film_form(initial=film_dictionary)
        return render(request,'filmupdate.html',{'form':form_instance}) 

    def post(self,request,*args,**kwargs):
        form_instance=film_form(request.POST)
        if form_instance.is_valid():
            data=form_instance.cleaned_data
            id_data=kwargs.get('id')
            film_model.objects.filter(id=id_data).update(**data)
            return redirect('/filmdisplay/')

