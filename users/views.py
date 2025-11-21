from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def registration_view(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponse('You have been successfully registered')
        return HttpResponse('Your form is not valid')

    else:
        form = UserCreationForm()

    return render(request,'users/index.html',{'form':form})

