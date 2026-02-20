from django.shortcuts import render
def get_guestpage(request):
    return render(request, 'guest/guestpage.html')
# Create your views here.
