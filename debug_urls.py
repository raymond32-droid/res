
from django.urls import resolve, reverse
from django.conf import settings
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'res.settings')
django.setup()

def check_url(url_path, expected_view_name):
    try:
        match = resolve(url_path)
        print(f"URL '{url_path}' resolves to view: {match.func.__name__} (Expected: {expected_view_name})")
        if match.func.__name__ != expected_view_name:
            print("  !!! MISMATCH DETECTED !!!")
    except Exception as e:
        print(f"Error resolving '{url_path}': {e}")

def check_reverse(view_name):
    try:
        url = reverse(view_name)
        print(f"View '{view_name}' reverses to URL: {url}")
    except Exception as e:
        print(f"Error reversing '{view_name}': {e}")

print("--- Checking URL Resolution ---")
check_url('/login/', 'custom_login')
check_url('/signup/', 'custom_signup')
check_url('/contacts/', 'contacts')
check_url('/book-table/', 'book_table')

print("\n--- Checking Reverse Lookup ---")
check_reverse('login')
check_reverse('signup')
check_reverse('contacts')
check_reverse('book_table')
