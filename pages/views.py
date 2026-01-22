from django.shortcuts import render

# ---------------------------------------------------------
# الصفحات الثابتة (Static Pages)
# ---------------------------------------------------------

def home(request):
    """عرض الصفحة الرئيسية"""
    return render(request, "main.html")

def about(request):
    """عرض صفحة من نحن"""
    return render(request, "about.html")

def contacts(request):
    """عرض صفحة اتصل بنا (معلومات الاتصال فقط)"""
    return render(request, "contacts.html")
