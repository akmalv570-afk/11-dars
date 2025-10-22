from django.urls import path
from . import views


urlpatterns = [
    path('',views.index,name='index'),
    path('create/',views.create,name='create'),
    path('search/',views.search,name='search'),
    path('stats/',views.stats,name='stats'),
    path('xodimlar/<int:xodim_id>',views.xodim,name='xodim'),
    path('edit/<int:xodim_id>',views.edit,name="edit"),
    path('delete/<int:xodim_id>',views.delete,name='delete')
]
