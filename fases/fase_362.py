# -*- coding: utf-8 -*-
"""Fase 362 — Calcular média dos dois últimos elementos em função."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "serie": [40, 60, 80, 100]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina media_ultimos2(xs) retornando sum(xs[-2:]) / 2, chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "serie": [40, 60, 80, 100]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba serie[-2:] com print() para conferir a janela."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 362,
    "titulo": "Janela Final",
    "conceito_logica": "Fatiar os dois últimos itens com [-2:] e calcular média em função",
    "boas_vindas_aria": "Fase 362: media_ultimos2() foca na tendência recente da série.",
    "missoes": [
        {
            "titulo": "Criar media_ultimos2(xs) e calcular sobre serie",
            "objetivo": "Defina media_ultimos2(xs) retornando sum(xs[-2:]) / 2, chame com serie e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A fatia xs[-2:] pega os dois últimos elementos; dividir a soma por 2 dá a média recente."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a média dos dois últimos valores de serie = [40, 60, 80, 100]."]},
                {"titulo": "Exemplo neutro", "exemplo": "def ult2(vs):\n    return sum(vs[-2:]) / 2\n\nprint(ult2([10, 20, 30]))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina media_ultimos2(xs), chame com serie e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Média recente calculada! Energia atual: {energia}.",
            "dicas": ["Retorne sum(xs[-2:]) / 2 e chame print(media_ultimos2(serie))."],
        },
        {
            "titulo": "Exibir a janela final serie[-2:]",
            "objetivo": "Use print(serie[-2:]) para exibir os dois últimos valores.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Inspecionar serie[-2:] confirma quais valores entraram na média."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre os dois últimos elementos de serie."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [10, 20, 30]\nprint(xs[-2:])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba serie[-2:] usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Janela final exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(serie[-2:])."],
        },
    ],
}
