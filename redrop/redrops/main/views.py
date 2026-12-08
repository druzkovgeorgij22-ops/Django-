from django.shortcuts import render, get_object_or_404, redirect
from .models import Product
from. models import Category
from. models import Contacts

def home(request):
    all_items = Product.objects.all()
    context = {
        'products': all_items
    }
    return render(request, 'main/home.html', context)

def contacts(request):
    return render(request, 'main/contacts.html')

def product_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    context = {
        'product': product
    }
    return render(request, 'main/product_detail.html', context)

def cart(request):
    # 1. Достаём словарь корзины из сессии (или пустой {}, если её ещё нет)
    session_cart = request.session.get('cart', {})

    # 2. Готовим пустой список для товаров и счётчик общей суммы
    cart_items = []
    total_price = 0

    # 3. Пробегаемся по каждой паре "id товара : количество"
    for product_id, quantity in session_cart.items():
        product = Product.objects.get(id=product_id)
        item_total = product.price * quantity  # сумма за эту позицию
        total_price += item_total              # прибавляем к общему итогу

        # Кладём готовый набор данных об одной строчке корзины в список
        cart_items.append({
            'product': product,
            'quantity': quantity,
            'item_total': item_total,
        })

    # 4. Упаковываем всё в context и передаём в шаблон
    context = {
        'cart_items': cart_items,
        'total_price': total_price,
    }
    return render(request, 'main/cart.html', context)

def cart_to_add(request, product_id):
    session_cart = request.session.get('cart', {})
    pid = str(product_id)
    session_cart[pid] = session_cart.get(pid, 0) + 1
    request.session['cart'] = session_cart
    request.session['cart'] = session_cart
    return redirect('cart')

def delete_cart(request, product_id):
    session_cart = request.session.get('cart', {})
    pid = str(product_id)

    # Удаляем товар из словаря по ключу pid (без ошибки, если ключа уже нет)
    session_cart.pop(pid, None)

    request.session['cart'] = session_cart
    return redirect('cart')

def botton_add(request, product_id):
    session_cart = request.session.get('cart', {})
    pid = str(product_id)
    session_cart[pid] += 1
    request.session['cart'] = session_cart
    return redirect('cart')

def botton_odd(request, product_id):
    session_cart = request.session.get('cart', {})
    pid = str(product_id)
    if pid in session_cart:
        session_cart[pid] -= 1
    if session_cart[pid] <=0:
        session_cart.pop(pid, None)
        request.session['cart'] = session_cart
        return redirect('cart')
    request.session['cart'] = session_cart
    return redirect('cart')

def category(request, category_id):
    categoryy = get_object_or_404(Category, id=category_id)
    products = Product.objects.filter(category=categoryy)

    return render(request, 'main/home.html', {
        'products': products,
        'category': categoryy,
    })


def add_save(request, product_id):
    session_save = request.session.get('save', {})
    pid = str(product_id)

    if pid in session_save:
        session_save.pop(pid, None)
    else:
        session_save[pid] = 1

    request.session['save'] = session_save
    return redirect(request.META.get('HTTP_REFERER', 'home'))


def save(request):
    session_save = request.session.get('save', {})
    products = Product.objects.filter(id__in=session_save.keys())
    return render(request, 'main/save_goods.html', {'products': products})

def contactss(request):
    contact = Contacts.objects.first()
    return render(request, 'main/contacts.html', {'contact': contact})