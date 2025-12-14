from django.shortcuts import render, redirect
from django.http import HttpResponse
from stock.models import Stock
from stock.form import StockForm

# Create your views here.
def stock_dashboard(request):
    return render(request, 'stock.html')

def add_client(request):

    if request.method == 'POST':
        form = StockForm(request.POST)
        if form.is_valid():
            Stock=form.save()
            return redirect(add_client)
        else:
           return render(request, 'stock/add_client.html', context={'form':form}) 
    else:
        form = StockForm() #to create a new form instance with cleared data
    return render(request, 'stock/add_client.html', context={'form':form})

def view_client(request):
    data_fetch = Stock.objects.all()
    return render(request, 'stock/view_list.html', context={'view_data':data_fetch})

def display_client(request, id):
    data_fetch = Stock.objects.get(id=id)
    return render(request, 'stock/display_client.html', context={'dc_data':data_fetch})

def delete_client(request, id):
    stock_info_delete = Stock.objects.get(id=id)
    stock_info_delete.delete()
    return redirect('view_client')

def update_client(request, id):
    if request.method == 'GET':
        client_info = Stock.objects.get(id=id)
        new_form = StockForm(instance=client_info)
        return render(request, 'stock/update_client.html', context={'form':new_form, 'id':id})
    if request.method == 'POST':
        get_info = Stock.objects.get(id=id)
        update_form_client = StockForm(request.POST, instance=get_info)
        if update_form_client.is_valid():
            update_form_client.save()
            return redirect('view_client')
    else:
        return HttpResponse('Invalid user information')

    
    

