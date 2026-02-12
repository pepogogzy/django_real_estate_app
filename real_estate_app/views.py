from django.shortcuts import render, redirect

from real_estate_app.forms import PropertyForm
from real_estate_app.models import Property


# Create your views here.
def index(request):
    property_list = Property.objects.filter(sold = False, area__gt=100)
    return render(request, template_name="index.html", context={"property_list": property_list})

def details(request, property_id):
    instance = Property.objects.filter(id=property_id).first()
    if request.method == 'POST':
        form = PropertyForm(request.POST, request.FILES, instance = instance)
        if form.is_valid():
            print(request.POST)
            if request.POST.get('sold') == 'on':
                instance.set_sold_status(True)
            form.save()
            return redirect('index')

    elif request.method == 'GET':
        form = PropertyForm(instance = instance)
        return render(request, template_name='details.html', context={'form': form, 'property': instance})