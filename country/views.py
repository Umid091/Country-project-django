from django.shortcuts import render, redirect
from .models import Country1
from .forms import CountryForm
from django.views import View

class list_view(View):
    def get(self,request):
        countries=Country1.objects.all()
        return render(request, 'index.html', {'data':countries})


class Detail_view(View):
    def get(self,request,id):
        countries=Country1.objects.get(id=id)
        return render(request,'detail.html' ,{'countries':countries})


class Create_country(View):
    def get(self,request):
        form=CountryForm()
        return render(request,'create.html',{'form':form})

    def post(self,request):
        form=CountryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')

        else:
            return render(request, 'create.html', {'form': form})


class UpdateCountryView(View):
    def get(self, request, id):
        country=Country1.objects.get( id=id)
        form=CountryForm(instance=country)
        return render(request, 'update.html', {'form': form})

    def post(self, request, id):
        country=Country1.objects.get( id=id)
        form = CountryForm(request.POST, instance=country)
        if form.is_valid():
            form.save()
            return redirect('index')
        return render(request, 'update.html', {'form': form})


class Deleteview(View):
    def get(self,request,id):
        form=Country1.objects.get(id=id)
        form.delete()
        return redirect('index')










