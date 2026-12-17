from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from .models import Category, Product


def list_product(request):
    categories = Category.objects.all()
    products = Product.objects.all()

    q = request.GET.get('q', '').strip()
    if q:
        products = products.filter(name__icontains=q)

    category = request.GET.get('category_id', '')
    if category.isdigit():
        category = int(category)
        products = products.filter(category_id=category)

    return render(request, 'shop/list.html', {
        'products': products,
        'categories': categories,
        'selected_category': category,
    })


def detail_product(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'shop/detail.html', {'product': product})


@login_required
def create_product(request):
    categories = Category.objects.all()
    if request.method == 'POST':
        Product.objects.create(
            name=request.POST.get('name'),
            description=request.POST.get('description'),
            price=request.POST.get('price'),
            category_id=request.POST.get('category_id'),
            image=request.FILES.get('image'),
        )
        return redirect('list_product')

    return render(request, 'shop/form.html', {'title': 'Add product', 'categories': categories})


def update_product(request, pk):
    product = get_object_or_404(Product, pk=pk)
    categories = Category.objects.all()
    if request.method == 'POST':
        product.name = request.POST.get('name')
        product.description = request.POST.get('description')
        product.price = request.POST.get('price')
        product.category_id = request.POST.get('category_id')
        if request.FILES.get('image'):
            product.image = request.FILES.get('image')
        product.save()
        return redirect('detail_product', pk=product.pk)

    return render(request, 'shop/form.html', {
        'title': 'Update product',
        'categories': categories,
        'product': product,
    })


def delete_product(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        product.delete()
        return redirect('list_product')
    return render(request, 'shop/delete.html', {'product': product})
