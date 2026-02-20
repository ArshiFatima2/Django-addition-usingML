from django.shortcuts import render

def index(request):
    return render(request, 'index.html')

def validate(request):
    if request.method == 'POST':
        num1 = int(request.POST.get('num1'))
        num2 = int(request.POST.get('num2'))
        num3 = num1 + num2
        return render(request, 'index.html', {'res': num3})

    return render(request, 'index.html')  # ← important fallback


'''
def validate(request):
    # your logic
    return render(request, 'index.html',{'res': num3})
    '''    