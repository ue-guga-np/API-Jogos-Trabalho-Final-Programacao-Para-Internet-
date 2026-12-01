import json

from django.http import JsonResponse, HttpResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt

from .models import Jogo

def jogo_para_dict(jogo):
    return {
        "id": jogo.id,
        "nome": jogo.nome,
        "desenvolvedora": jogo.desenvolvedora,
        "ano": jogo.ano,
        "preco_pago": jogo.preco_pago,
        "porcentagem_completo": jogo.porcentagem_completo,
        "conquistas_total": jogo.conquistas_total,
        "conquistas_realizadas": jogo.conquistas_realizadas,
        "zerado": jogo.zerado,
        "platinado": jogo.platinado
    }

@csrf_exempt
def jogos(request):
    if request.method == "GET":
        lista = []
        for jogo in Jogo.objects.all().order_by("nome"):
            lista.append(jogo_para_dict(jogo))
        return JsonResponse({"jogos": lista})
    
    if request.method == "POST":
        try:
            dados = json.loads(request.body)
        except json.JSONDecodeError:
            return JsonResponse({"erro": "JSON inválido."}, status=400)

        for campo in ["nome", "desenvolvedora", "ano", "preco_pago", "porcentagem_completo",
        "conquistas_total", "conquistas_realizadas", "zerado","platinado"]:
            if campo not in dados or dados[campo] is None or dados[campo] == "":
                return JsonResponse({"erro": f"O campo {campo} é obrigatório."}, status=400)
        
        jogo = Jogo.objects.create(
            nome = dados["nome"],
            desenvolvedora = dados["desenvolvedora"],
            ano = dados["ano"],
            preco_pago = dados["preco_pago"],
            porcentagem_completo = dados["porcentagem_completo"],
            conquistas_total = dados["conquistas_total"],
            conquistas_realizadas = dados["conquistas_realizadas"],
            zerado = dados["zerado"],
            platinado = dados["platinado"],
        )
        return JsonResponse(jogo_para_dict(jogo), status=201)

    return JsonResponse({"erro": "Método não permitido."}, status=405)

@csrf_exempt
def jogo_detalhe(request, id):
    try:
        jogo = Jogo.objects.get(id=id)
    except Jogo.DoesNotExist:
        return JsonResponse({"erro": "Jogo não encontrado."}, status=404)
    
    if request.method == "GET":
        return JsonResponse(jogo_para_dict(jogo))

    if request.method == "PUT":
        try:
            dados = json.loads(request.body)
        except json.JSONDecodeError:
            return JsonResponse({"erro": "JSON inválido."}, status=400)

        jogo.nome = dados.get("nome", jogo.nome)
        jogo.desenvolvedora = dados.get("desenvolvedora", jogo.desenvolvedora)
        jogo.ano = dados.get("ano", jogo.ano)
        jogo.preco_pago = dados.get("preco_pago", jogo.preco_pago)
        jogo.porcentagem_completo = dados.get("porcentagem_completo", jogo.porcentagem_completo)
        jogo.conquistas_total = dados.get("conquistas_total", jogo.conquistas_total)
        jogo.conquistas_realizadas = dados.get("conquistas_realizadas", jogo.conquistas_realizadas)
        jogo.zerado = dados.get("zerado", jogo.zerado)
        jogo.platinado = dados.get("platinado", jogo.platinado)
        jogo.save()

        return JsonResponse(jogo_para_dict(jogo))

    if request.method == "DELETE":
        jogo.delete()
        return HttpResponse(status=204)

    return JsonResponse({"erro": "Método não permitido."}, status=405)

def pagina(request):
    return render(request, "jogos/index.html")