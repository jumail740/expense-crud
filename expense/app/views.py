from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import login,logout,authenticate
from .models import Expense
from django.db.models import Q
from django.contrib.auth.decorators import login_required

# Create your views here.
def register_view(req):
    if req.method=='POST':
        username=req.POST.get('username')
        password=req.POST.get('password')
        cnfm_password=req.POST.get('cnfm_password')
        
        if password==cnfm_password:
            user=User.objects.create_user(username=username,password=password)
            return redirect('login')
        else:
            return redirect('register')
     
    return render(req,'register.html')

def login_view(req):
    if req.method=='POST':
        username=req.POST.get('username')
        password=req.POST.get('password')
        
        user=authenticate(req,username=username,password=password)
        
        if user is not None:
            login(req,user)
            return redirect('home')
        else:
            return redirect('register')
    return render(req,'login.html')

def logout_view(req):
    logout(req)
    return redirect('login')
        
@login_required       
def home(req):
    if req.user.is_authenticated:
        
        query=req.GET.get('q')
        filter_date= req.GET.get('fil')
        month= req.GET.get('month')
        
        expense = Expense.objects.filter(user=req.user)
        
        
        if query:
            expense = expense.filter(
                
              Q(title__icontains=query) |
              Q(category__icontains=query)
        )
        if filter_date:
            
            expense = expense.filter(date__icontains=filter_date)
        if month:
            expense = expense.filter(date__icontains=month)
        

    return render(req,'home.html',{'expense':expense})

@login_required       
def add_expense(req):
    if req.user.is_authenticated:
        if req.method=='POST':
            title=req.POST.get('title')
            description=req.POST.get('description')
            amount=req.POST.get('amount')
            category=req.POST.get('category')
            date=req.POST.get('date')
            user=req.user
            
            Expense.objects.create(
                user=req.user,
                title=title,
                description=description,
                amount=amount,
                category=category,
                date=date,
                
            )
            return redirect('home')
    return render(req,'add.html')


@login_required       
def edit_expense(req,id):
    if req.user.is_authenticated:
        expense=get_object_or_404(Expense,id=id)
        if req.method=='POST':
            title=req.POST.get('title')
            description=req.POST.get('description')
            amount=req.POST.get('amount')
            category=req.POST.get('category')
            date=req.POST.get('date')
            user=req.user
            
            Expense.objects.filter(id=id).update(title=title,description=description,amount=amount,category=category,date=date,user=req.user)
            
            return redirect('home')
    return render(req,'edit.html',{'expense':expense})

@login_required
def delete_expense(req,id):
    if req.user.is_authenticated:
        expense=get_object_or_404(Expense,id=id)
        expense.delete()
        return redirect('home')
    
    