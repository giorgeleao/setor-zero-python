# -*- coding: utf-8 -*-
"""Fase 72 — Encontrar o primeiro elemento que satisfaz uma condição e parar com break."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "leituras": [15, 42, 98, 65, 110]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Percorra leituras com for, exiba o primeiro valor > 80 com print() e encerre com break."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "rotas": [
            {"id": "R1", "ok": True},
            {"id": "R2", "ok": False},
            {"id": "R3", "ok": False},
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Encontre a primeira rota com ok == False, exiba seu 'id' com print() e use break."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 72,
    "titulo": "Primeiro Alerta",
    "conceito_logica": "Localizar a primeira ocorrência de uma condição usando for + if + break",
    "boas_vindas_aria": "Fase 72: quando só precisamos do primeiro caso que atende à regra, break economiza trabalho.",
    "missoes": [
        {
            "titulo": "Achar primeira leitura acima de 80",
            "objetivo": "Use for em leituras, imprima o primeiro valor > 80 com print() e pare com break.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Colocar break logo após encontrar o primeiro item válido evita continuar testando o resto da lista."]},
                {"titulo": "História e contexto", "paragrafos": ["A lista leituras tem [15, 42, 98, 65, 110]. Identifique o primeiro valor acima de 80."]},
                {"titulo": "Exemplo neutro", "exemplo": "nums = [4, 12, 25, 30]\nfor n in nums:\n    if n > 10:\n        print(n)\n        break"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Encontre o primeiro valor > 80 em leituras, exiba com print() e use break."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Primeiro pico localizado! Energia atual: {energia}.",
            "dicas": ["Dentro de if v > 80:, chame print(v) e na linha seguinte escreva break."],
        },
        {
            "titulo": "Achar primeira rota com falha (ok == False)",
            "objetivo": "Percorra rotas e exiba o \"id\" da primeira rota com not r[\"ok\"] (ou r[\"ok\"] == False) usando break.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O padrão for + if + break funciona igualmente bem em listas de dicionários."]},
                {"titulo": "História e contexto", "paragrafos": ["Verifique rotas e localize o primeiro trecho que não está ok."]},
                {"titulo": "Exemplo neutro", "exemplo": 'itens = [{"cod": "A", "ok": True}, {"cod": "B", "ok": False}]\nfor it in itens:\n    if not it["ok"]:\n        print(it["cod"])\n        break'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba o \"id\" da primeira rota com falha e encerre o laço com break."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Primeira rota com falha identificada! Energia atual: {energia}.",
            "dicas": ["Use if not r[\"ok\"]: para pegar quando ok é False, imprima r[\"id\"] e dê break."],
        },
    ],
}