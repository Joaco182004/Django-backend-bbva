from django.shortcuts import render
from django.http import JsonResponse

def generar_url_bbva(request):
    url_base = request.GET.get("url_base")

    if not url_base:
        return JsonResponse({"error": "Falta parámetro url_base"}, status=400)

    url_final = url_base.replace("/v2/", "/v3/").replace("PENDING", "authorize/login")

    return JsonResponse({
        "url": url_final
    })