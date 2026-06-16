from django.shortcuts import render, get_object_or_404, redirect
from .models import NewsSite, Avtor, Category
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login

def home_page(request):
    # Filtrlangan qidiruvni qo'llab-quvvatlash uchun GET parametrini o'qiymiz
    query = request.GET.get('q', '')
    news_list = NewsSite.objects.all()
    if query:
        news_list = news_list.filter(title__icontains=query)
    news_list = news_list.order_by('-created_at')
    
    # Ma'lumotlarni HTML sahifaga (template-ga) 'yangiliklar' nomi bilan uzatamiz
    context = {
        'yangiliklar': news_list,
        'q': query,
    }
    return render(request, 'home.html', context)

def register_page(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        # MANA SHU QATORNI TO'G'RILANG:
        if form.is_valid():  # <- 'is_field_valid' emas, aynan shunday bo'lsin!
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'register.html', {'form': form})

def dashboard_home(request):
    news_list = NewsSite.objects.all().order_by('-created_at')
    return render(request, 'dashboard.html', {'yangiliklar': news_list})

# Yangi yangilik qo'shish oynasi
def dashboard_add(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        image = request.FILES.get('image') # Rasmni fayl ko'rinishida olamiz
        category_id = request.POST.get('category')
        author_id = request.POST.get('author')
        
        # Bazaga saqlaymiz
        NewsSite.objects.create(
            title=title,
            description=description,
            image=image,
            category_id=category_id,
            author_id=author_id
        )
        return redirect('dashboard_home')
        
    categories = Category.objects.all()
    authors = Avtor.objects.all()
    return render(request, 'dashboard_add.html', {'categories': categories, 'authors': authors})

# Yangilikni o'chirish funksiyasi
def dashboard_delete(request, pk):
    yangilik = get_object_or_404(NewsSite, pk=pk)
    yangilik.delete()
    return redirect('dashboard_home')

def news_detail(request, pk):
    yangilik = get_object_or_404(NewsSite, pk=pk)
    return render(request, 'detail.html', {'yangilik': yangilik})
# Create your views here.
