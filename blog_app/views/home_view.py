from django.shortcuts import render



def renderHomePage(request):
    return render(request,'home/index.html')