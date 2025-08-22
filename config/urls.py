from django.contrib import admin
from django.urls import include, path
from . import views 

urlpatterns = [
    path('',views.blog,name='blog'),
    path('admin/', admin.site.urls),
    path('ai/', include('ai.urls')),
    path('blog/', include('blog.urls')),
    path('users/', include('users.urls')),
    path('post/', include('post.urls')),
    ]
