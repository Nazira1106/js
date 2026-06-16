from django.contrib import admin
from django.urls import path
from js_app.views import home_page, news_detail
# Rasmlar yo'lini yoqish uchun kerakli modullar:
from django.conf import settings
from django.conf.urls.static import static
from js_app.views import register_page
from js_app.views import dashboard_home, dashboard_add, dashboard_delete

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home_page, name='home'),
    path('register/', register_page, name='register'),
    path('dashboard/', dashboard_home, name='dashboard_home'),
    path('dashboard/add/', dashboard_add, name='dashboard_add'),
    path('dashboard/delete/<int:pk>/', dashboard_delete, name='dashboard_delete'), 
    path('news/<int:pk>/', news_detail, name='news_detail'),
]

# Agar loyiha sozlamalarida MEDIA yoqilgan bo'lsa, uni urls-ga ulaymiz
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)