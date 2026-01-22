from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib import messages
from .forms import SignupForm, LoginForm

# ---------------------------------------------------------
# المصادقة (Authentication)
# ---------------------------------------------------------

def custom_login(request):
    """تسجيل الدخول"""
    # إذا كان المستخدم مسجلاً للدخول بالفعل، نوجهه لصفحة الحجز
    if request.user.is_authenticated:
        return redirect('book_table')
    
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, "تم تسجيل الدخول بنجاح")
            return redirect('book_table')
        else:
            # عرض الأخطاء في حال فشل تسجيل الدخول
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f"{error}")
    else:
        form = LoginForm()
    
    return render(request, 'login.html', {'form': form})

def custom_signup(request):
    """إنشاء حساب جديد"""
    if request.user.is_authenticated:
        return redirect('book_table')

    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            login(request, user)
            messages.success(request, "✅ تم إنشاء حسابك بنجاح! مرحباً بك")
            return redirect('book_table')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f"{field}: {error}")
    else:
        form = SignupForm()
    
    return render(request, 'signup.html', {'form': form})

def custom_logout(request):
    """تسجيل الخروج"""
    logout(request)
    return redirect('home')
