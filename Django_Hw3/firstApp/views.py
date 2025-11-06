import json

from django.http import JsonResponse, HttpResponse, HttpResponseRedirect
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt

from .models import SomeDataRepo

# Create your views here.

my_cache = {}
data_repo = SomeDataRepo()

def item(request, item_id: int):
    global my_cache, data_repo

    cache_key = item_id
    if cache_key in my_cache:
        return JsonResponse(my_cache[cache_key])

    data = data_repo.get_data(item_id)
    my_cache[cache_key] = data
    return JsonResponse(data)

def normal_json(request):
    try:
        data = json.loads(request.body)
    except Exception as e:
        return HttpResponse(e)

    name = data.get('name')
    age = data.get('age')

    if not isinstance(age, int) or not isinstance(name, str):
        return HttpResponse("Invalid Types")

    norm = {
        'name': name.capitalize(),
        'age': age
    }
    return JsonResponse(norm)


def user_agent_check(request):
    user_agent = request.META.get('HTTP_USER_AGENT', '').lower()

    if not user_agent:
        return HttpResponse("Invalid User-Agent")
    elif user_agent not in ["android", "iphone"]:
        return HttpResponseRedirect("/data/mobile")
    else:
        return HttpResponseRedirect("/data/comp")


def mobile(request):
    return HttpResponse("Mobile")

def comp(request):
    return HttpResponse("Computer")

data_dict = {"foo": "bar", "number": 123}

def get_data_by_key(request, key):
    if key not in data_dict:
        return HttpResponse("Key not found")
    return JsonResponse({key: data_dict[key]})

@csrf_exempt
def update_data(request):
    if request.method != "POST":
        return HttpResponse("Invalid Method")

    try:
        new_data = json.loads(request.body)
        if not isinstance(new_data, dict):
            return HttpResponse("Invalid Types")
    except Exception:
        return HttpResponse("Invalid Data")

    data_dict.update(new_data)
    return HttpResponse("Success")