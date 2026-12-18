# -*- coding: utf-8 -*-
"""Fase 438 — Calcular média segura com guarda para lista vazia."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "valores": [20, 40, 60]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina media_segura(xs) retornando sum(xs)/len(xs) if xs else 0, chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "valores": []}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Chame media_segura(valores) com lista vazia e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 438,
    "titulo": "Média Blindada",
    "conceito_logica": "Evitar ZeroDivisionError com guarda condicional em função",
    "boas_vindas_aria": "Fase 438: media_segura() retorna 0 quando não há amostras para evitar divisão por zero.",
    "missoes": [
        {
            "titulo": "Criar media_segura(xs) e calcular sobre [20, 40, 60]",
            "objetivo": "Defina media_segura(xs) retornando sum(xs) / len(xs) if xs else 0, chame e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Testar if xs garante que len(xs) nunca seja zero no denominador."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a média de valores = [20, 40, 60]."]},
                {"titulo": "Exemplo neutro", "exemplo": "def ms(vs):\n    return sum(vs) / len(vs) if vs else 0\n\nprint(ms([10, 20]))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina media_segura(xs), chame e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Média segura calculada! Energia atual: {energia}.",
            "dicas": ["Retorne sum(xs) / len(xs) if xs else 0 e chame print(media_segura(valores))."],
        },
        {
            "titulo": "Testar media_segura(valores) com lista vazia []",
            "objetivo": "Use print(media_segura(valores)) para exibir 0.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Quando xs está vazia, o ramo else devolve 0 sem lançar exceção."]},
                {"titulo": "História e contexto", "paragrafos": ["Confirme o retorno de media_segura([]) para valores = []."]},
                {"titulo": "Exemplo neutro", "exemplo": "def ms(vs):\n    return sum(vs) / len(vs) if vs else 0\n\nprint(ms([]))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba media_segura(valores) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Guarda contra lista vazia confirmada! Energia atual: {energia}.",
            "dicas": ["Escreva print(media_segura(valores))."],
        },
    ],
}
