from django.shortcuts import render
from django.http import HttpResponse
from django.views import View
from .forms import ReservationForm
# Create your views here.
def hello_wrold(request):
    return HttpResponse("hello World")



class HelloKhush(View):
    def get(self, request):
        return HttpResponse("Hello Khush")
    


def home(request):
    form = ReservationForm()

    if request.method == 'POST':
        form = ReservationForm(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponse("Successfully submited")
        
    return render(request, 'index.html', {'form': form }) 