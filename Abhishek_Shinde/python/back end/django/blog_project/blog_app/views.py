from django.shortcuts import render
from .models import Product
import datetime
import requests
# 1. Display Message
def display_message(request):
    return render(request, 'display.html', {'message': 'Hello Abhishek, Tuza Dukaan Chaan Chalnar!'})

# 2. Home - Product List
def home(request):
    products = Product.objects.all()
    return render(request, 'home.html', {'products': products})

# 3. Date
def date_view(request):
    today = datetime.date.today()
    return render(request, 'date.html', {'today': today})

# 4. Calculator
def calculator(request):
    a = int(request.GET.get('a', 10))
    b = int(request.GET.get('b', 5))
    result = a + b
    return render(request, 'calculator.html', {'a': a, 'b': b, 'result': result})

# 5. If Demo
def if_demo(request):
    age = 20
    if age >= 18:
        msg = "Tu Adult Ahes"
    else:
        msg = "Tu Chota Ahes"
    return render(request, 'ifdemo.html', {'age': age, 'msg': msg})

# 6. For Demo
def for_demo(request):
    items = ['Shirt', 'Pant', 'Shoes', 'Cap']
    return render(request, 'fordemo.html', {'items': items})

# 7. Call Rest API + 8. User Data HTML
def call_rest_api(request):
    response = requests.get('https://jsonplaceholder.typicode.com/users')
    users = response.json()
    return render(request, 'userdata.html', {'users': users})

# 9. User Data to Function
def user_data(request):
    users = [
        {'name': 'Abhishek', 'city': 'Pune'},
        {'name': 'Rahul', 'city': 'Mumbai'},
        {'name': 'Priya', 'city': 'Nashik'},
    ]
    return render(request, 'userdata2.html', {'users': users})

# 11. Call Rest API 2
def call_rest_api2(request):
    response = requests.get('https://jsonplaceholder.typicode.com/users/1')
    user = response.json()
    return render(request, 'singleuser.html', {'user': user})

# 12. Load User
def load_user(request):
    response = requests.get('https://jsonplaceholder.typicode.com/users')
    users = response.json()
    return render(request, 'loaduser.html', {'users': users})
