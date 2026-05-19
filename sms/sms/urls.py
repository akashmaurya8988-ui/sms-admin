from django.contrib import admin
from django.urls import path, include

from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import RedirectView

urlpatterns = [
    # redirect root to home page
    path('', RedirectView.as_view(url='/login/')),
    # Admin pannel
    path('admin/', admin.site.urls),
    #Accounts apps
    path('', include('accounts.urls')),
    path('', include('students.urls')),

]

# Media Files

if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )