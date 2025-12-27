from django.shortcuts import render
from .models import Product
from .forms import ProductForm

# Create your views here.
def getProducts(request):
    products = Product.objects.all()
    print("Products",products)

    return render(
        request,
        template_name='products.html',
        context={
            'products' : products
        }
        )

def addProduct(request):
    if request.method == "post":
        pass
    else:
        form = ProductForm()
        return render(
            request,
            template_name="add_product.html",
            context={"form": form}
            )
    