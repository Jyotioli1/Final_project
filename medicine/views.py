from django.shortcuts import render, redirect
from django.http import HttpResponse
from medicine.models import Medicine
from medicine.form import MedicineForm

# Create your views here.
def medicine_dashboard(request):
   
    return render(request, 'medicine.html',)

def add_medicine(request):
   
    if request.method == 'POST':
        form = MedicineForm(request.POST)
        if form.is_valid():
            Medicine=form.save()
            return redirect('add_medicine')
        else:
            return render(request, 'customer/add_customer.html',  context={"form": form})
    else:
        form = MedicineForm() #to create a new form instance with cleared data
    return render(request, 'customer/add_customer.html', context={'form':form})

def view_medicine(request):
    data_fetch = Medicine.objects.all()
    return render(request, 'customer/view_list.html', context={'send_data':data_fetch})

def display_medicine(request,id):
    data_fetch = Medicine.objects.get(id=id)
    return render(request, 'customer/display_medicine.html', context={'dm_data':data_fetch})

def delete_medicine(request,id):
    medicine_info_delete = Medicine.objects.get(id=id)
    medicine_info_delete.delete()
    return redirect('view_medicine')

def update_medicine(request, id):
    if request.method == 'GET':
        medicine_info = Medicine.objects.get(id=id)
        new_form = MedicineForm (instance=medicine_info)
        return render(request, 'customer/update_medicine.html', context={'post_data': new_form, 'id':id})
    if request.method == 'POST':
        get_info = Medicine.objects.get(id=id)
        update_form_medicine = MedicineForm(request.POST, instance=get_info)
        if update_form_medicine.is_valid():
            update_form_medicine.save()
        return redirect('view_medicine')
    else:
        return HttpResponse('Invalid user information')
        


