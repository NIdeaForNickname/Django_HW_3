from django.http import HttpResponse
from django.urls import path
from . import views

urlpatterns = [
    path("item/<int:item_id>", views.item),
    path("normalize/", views.normal_json),
    path("user-agent/", views.user_agent_check),
    path("mobile/", views.mobile),
    path("comp/", views.comp),
    path("data/<str:key>", views.get_data_by_key),
    path("update-data", views.update_data),
    path("restricted-area/", lambda x: HttpResponse("Hello from restricted area"))
]