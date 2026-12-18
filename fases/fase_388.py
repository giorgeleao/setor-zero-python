# -*- coding: utf-8 -*-
"""Fase 388 — Calcular distribuição percentual de lista em função."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "partes": [25, 75]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina proporcoes(xs) retornando [round(x / sum(xs) * 100, 1) for x in xs], chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "partes": [25, 75]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sum(proporcoes(partes)) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 388,
    "titulo": "Fatia Percentual",
    "conceito_logica": "Normalizar valores em percentual do total usando função reutilizável",
    "boas_vindas_aria": "Fase 388: proporcoes() mostra o peso relativo de cada parcela no total.",
    "missoes": [
        {
            "titulo": "Criar proporcoes(xs) e aplicar em partes ([25, 75])",
            "objetivo": "Defina proporcoes(xs) retornando [round(x / sum(xs) * 100, 1) for x in xs], chame e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Dividir cada item por sum(xs) e multiplicar por 100 converte partes em percentuais."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule os percentuais de partes = [25, 75]."]},
                {"titulo": "Exemplo neutro", "exemplo": "def pcts(vs):\n    tot = sum(vs)\n    return [round(v / tot * 100, 1) for v in vs]\n\nprint(pcts([1, 3]))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina proporcoes(xs), chame e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Proporções calculadas! Energia atual: {energia}.",
            "dicas": ["Retorne [round(x / sum(xs) * 100, 1) for x in xs] e chame print(proporcoes(partes))."],
        },
        {
            "titulo": "Conferir a soma de proporcoes(partes)",
            "objetivo": "Use print(sum(proporcoes(partes))) para exibir a soma dos percentuais.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Somar os percentuais retornados confirma o fechamento próximo de 100.0."]},
                {"titulo": "História e contexto", "paragrafos": ["Verifique a soma de proporcoes(partes)."]},
                {"titulo": "Exemplo neutro", "exemplo": "def pcts(vs):\n    tot = sum(vs)\n    return [round(v / tot * 100, 1) for v in vs]\n\nprint(sum(pcts([1, 3])))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(proporcoes(partes)) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Soma percentual conferida! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(proporcoes(partes)))."],
        },
    ],
}
