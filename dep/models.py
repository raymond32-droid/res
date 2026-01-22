from django.db import models
from django.contrib.auth.models import User

# 1. جدول تصنيفات الطعام (مثلاً: مشويات، حلويات، مشروبات)
class Category(models.Model):
    name = models.CharField(max_length=50, verbose_name="اسم التصنيف")

    def __str__(self):
        return self.name

# 2. جدول الوجبات (يرتبط بالتصنيف - ForeignKey)
class Meal(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, verbose_name="التصنيف")
    name = models.CharField(max_length=100, verbose_name="اسم الوجبة")
    description = models.TextField(verbose_name="وصف الوجبة")
    price = models.DecimalField(max_digits=6, decimal_places=2, verbose_name="السعر")
    #image = models.ImageField(upload_to='meals/', verbose_name="صورة الوجبة")

    def __str__(self):
        return self.name

# 3. جدول حجز الطاولات (يرتبط بالمستخدم - ForeignKey)
class Booking(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="العميل")
    guest_count = models.IntegerField(verbose_name="عدد الأفراد")
    booking_date = models.DateField(verbose_name="تاريخ الحجز")
    booking_time = models.TimeField(verbose_name="وقت الحجز")
    special_request = models.TextField(blank=True, null=True, verbose_name="طلبات خاصة")

    def __str__(self):
        return f"حجز باسم {self.user.username} في {self.booking_date}"

# 4. جدول الطلبات (يرتبط بالمستخدم وبالوجبة - ForeignKey)
class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="العميل")
    booking = models.ForeignKey(Booking, on_delete=models.CASCADE, verbose_name="الحجز", null=True, blank=True)
    meal = models.ForeignKey(Meal, on_delete=models.CASCADE, verbose_name="الوجبة")
    quantity = models.PositiveIntegerField(default=1, verbose_name="الكمية")
    order_at = models.DateTimeField(auto_now_add=True, verbose_name="وقت الطلب")
    
    def __str__(self):
        return f"طلب {self.meal.name} - {self.user.username}"