from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
import json

# استيراد النماذج (Models) والفورم (Forms)
from .models import *
from .forms import BookingSessionForm

# ---------------------------------------------------------
# سير عملية الحجز (Reservation Flow)
# ---------------------------------------------------------

# الخطوة 1: اختيار التاريخ والوقت (معلومات الحجز)
def book_table(request):
    if not request.user.is_authenticated:
        return redirect('login') 
    
    if request.method == 'POST':
        form = BookingSessionForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            # حفظ بيانات الحجز في الجلسة (Session) مؤقتاً
            request.session['booking_info'] = {
                'date': str(data['booking_date']),
                'time': str(data['booking_time']),
                'guests': data['guest_count'],
                'special': data['special_request']
            }
            request.session.modified = True 
            return redirect('menu') 
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f"خطأ في {field}: {error}")
    else:
        # يمكن هنا استرجاع البيانات السابقة إذا أردنا
        form = BookingSessionForm()

    return render(request, 'reservation.html', {'form': form})

# الخطوة 2: قائمة الطعام (Menu) وإدارة السلة
def menu(request):
    meals = Meal.objects.all()
    return render(request, "menu.html", {'meals': meals})

def add_to_cart(request, meal_id):
    """إضافة وجبة إلى السلة في الجلسة"""
    if 'cart' not in request.session:
        request.session['cart'] = {}
    
    cart = request.session['cart']
    meal_id_str = str(meal_id)
    
    if meal_id_str in cart:
        cart[meal_id_str] += 1
    else:
        cart[meal_id_str] = 1
    
    request.session.modified = True
    return redirect('menu') 

def cart_view(request):
    """عرض السلة"""
    # التأكد من أن المستخدم قد بدأ الحجز أولاً
    if 'booking_info' not in request.session:
         messages.warning(request, "الرجاء بدء الحجز أولاً")
         return redirect('book_table')

    booking_info = request.session['booking_info']
    cart = request.session.get('cart', {})
    
    # تجهيز عناصر السلة للعرض وحساب السعر
    cart_items = []
    total_price = 0
    for mid, qty in cart.items():
        meal = get_object_or_404(Meal, id=int(mid))
        total = meal.price * qty
        total_price += total
        cart_items.append({
            'meal': meal,
            'qty': qty,
            'total': total
        })

    context = {
        'booking_info': booking_info,
        'cart_items': cart_items,
        'total_price': total_price
    }
    return render(request, 'cart.html', context)

def update_cart(request):
    """تحديث السلة عن طريق AJAX (زيادة، نقصان، حذف)"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            meal_id = str(data.get('mealId'))
            action = data.get('action')
            
            cart = request.session.get('cart', {})
            
            if action == 'add':
                cart[meal_id] = cart.get(meal_id, 0) + 1
            elif action == 'remove':
                if meal_id in cart:
                    cart[meal_id] -= 1
                    if cart[meal_id] <= 0:
                        del cart[meal_id]
            elif action == 'delete':
                if meal_id in cart:
                    del cart[meal_id]
            
            request.session['cart'] = cart
            request.session.modified = True
            
            return JsonResponse({'status': 'success'})
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)}, status=400)
    
    return JsonResponse({'status': 'invalid request'}, status=400)

def confirm_booking(request):
    """تأكيد الحجز وحفظه في قاعدة البيانات"""
    if request.method == 'POST':
        if 'booking_info' not in request.session:
             return redirect('book_table')

        info = request.session['booking_info']
        cart = request.session.get('cart', {})
        user = request.user

        # إنشاء الحجز
        booking = Booking.objects.create(
            user=user,
            booking_date=info['date'],
            booking_time=info['time'],
            guest_count=info['guests'],
            special_request=info['special']
        )

        # إنشاء الطلبات المرتبطة بالحجز
        for mid, qty in cart.items():
            meal = Meal.objects.get(id=int(mid))
            Order.objects.create(
                user=user,
                booking=booking,
                meal=meal,
                quantity=qty
            )
        
        # تنظيف الجلسة بعد إتمام الحجز
        request.session.pop('booking_info', None)
        request.session.pop('cart', None)
        request.session.modified = True
        
        return render(request, 'success.html')
    
    return redirect('cart_view')

# ---------------------------------------------------------
# إدارة الحجوزات (Booking CRUD)


@login_required
def my_bookings(request):
    """عرض قائمة حجوزات المستخدم (Read)"""
    bookings = Booking.objects.filter(user=request.user).order_by('-booking_date', '-booking_time')
    return render(request, 'my_bookings.html', {'bookings': bookings})

@login_required
def edit_booking(request, booking_id):
    """تعديل حجز موجود (Update)"""
    booking = get_object_or_404(Booking, id=booking_id, user=request.user)
    
    if request.method == 'POST':
        form = BookingSessionForm(request.POST, instance=booking)
        if form.is_valid():
            form.save()
            messages.success(request, "تم تعديل الحجز بنجاح ✅")
            return redirect('my_bookings')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f"خطأ في {field}: {error}")
    else:
        form = BookingSessionForm(instance=booking)
    
    return render(request, 'edit_booking.html', {'form': form, 'booking': booking})

@login_required
def cancel_booking(request, booking_id):
    """إلغاء حجز (Delete)"""
    booking = get_object_or_404(Booking, id=booking_id, user=request.user)
    
    if request.method == 'POST':
        booking.delete()
        messages.success(request, "تم إلغاء الحجز بنجاح 🗑️")
        return redirect('my_bookings')
    
    # صفحة تأكيد الحذف
    return render(request, 'confirm_cancel.html', {'booking': booking})
