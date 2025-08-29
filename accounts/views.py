from django.shortcuts import render, redirect
from accounts.models import User
from django.contrib.auth.hashers import make_password, check_password

# Create your views here.
def register_view(request):
    if request.method == 'POST':
        if not User.objects.filter(email_id=request.POST['emailid']).exists():
            new_user = User()
            new_user.first_name = request.POST['firstname']
            new_user.last_name = request.POST['lastname']
            new_user.email_id = request.POST['emailid']
            new_user.password = make_password(request.POST['password'])   
            new_user.save()
            return redirect('login')
        else:
            return render(request, 'register.html', {'error_message': "User is already registered"})
    else:
        return render(request, 'register.html')

def login_view(request):
    if request.method == 'POST':
        if User.objects.filter(email_id=request.POST['emailid']).exists():
            user = User.objects.get(email_id=request.POST['emailid'])
            if check_password(request.POST['password'], user.password):
                request.session['is_authenticated'] = True
                request.session['email_id'] = request.POST['emailid']
                request.session['first_name'] = user.first_name
                return redirect('home')
            else:
                return render(request, 'login.html', {'error_message': "Incorrect email id or password"})
        else:
            return render(request, 'login.html', {'error_message': "Incorrect email id or password"})    
    else:
        return render(request, 'login.html')

def profile_view(request):
    if request.session['is_authenticated']:
        return render(request, 'profile.html', 
        {'user': User.objects.get(email_id=request.session['email_id'])})
    else:
        return redirect('login')

def edit_profile_view(request):
    if request.session['is_authenticated']:
        if request.method == 'POST':
            user = User.objects.get(email_id=request.session['email_id'])
            user.first_name = request.POST['firstname']
            user.last_name = request.POST['lastname']
            user.email_id = request.POST['emailid']
            if 'profilepic' in request.FILES:
                user.image = request.FILES['profilepic']
            user.save()
            request.session['email_id'] = request.POST['emailid']
            return redirect('profile')
        else:
            return render(request, 'editprofile.html', 
            {'user': User.objects.get(email_id=request.session['email_id'])})
    else:
        return redirect('login')

def change_password_view(request):
    if request.session['is_authenticated']:
        if request.method == 'POST':
            user = User.objects.get(email_id=request.session['email_id'])
            if check_password(request.POST['old-password'], user.password):
                if request.POST['new-password'] == request.POST['confirm-password']:
                    user.password = make_password(request.POST['new-password'])
                    user.save()
                    return render(request, 'ChangePassword.html', {'success_message': "Password is changed successfully"})         
                else:
                    return render(request, 'ChangePassword.html', {'error_message': "New and Confirm Passwords mismatched"})         
            else:
                return render(request, 'ChangePassword.html', {'error_message': "Incorrect Old Password"})     
        else:
            return render(request, 'ChangePassword.html') 
    else:
        return redirect('login')

def logout_view(request):
    if request.session['is_authenticated']:
        request.session['is_authenticated'] = False
        request.session['email_id'] = None
        return redirect('login')
    else:
        return redirect('login')
