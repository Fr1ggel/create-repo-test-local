from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def home_view(request, *args, **kwargs):
    return render(request, 'home.html', {})

def test_view(request, *args, **kwargs):
    return render(request, 'test.html', {})

def py_view(request):
    context = {
        'py_object': 'Unser Object!',
        'py_list': ['blau', 'lila', 'pink']
    }
    return render(request, 'py.html', context)