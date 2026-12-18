# -*- coding: utf-8 -*-
"""Fase 382 — Calcular amplitude de leituras com max() e min() em função."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "leituras": [35, 90, 45, 70]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina amplitude(xs) retornando max(xs) - min(xs), chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "leituras": [35, 90, 45, 70], "limite": 60}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba amplitude(leituras) <= limite com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 382,
    "titulo": "Amplitude Térmica",
    "conceito_logica": "Medir variação total com max(xs) - min(xs) e comparar com limite",
    "boas_vindas_aria": "Fase 382: amplitude() mede a distância entre o pico e o vale da série.",
    "missoes": [
        {
            "titulo": "Criar amplitude(xs) e calcular para leituras",
            "objetivo": "Defina amplitude(xs) retornando max(xs) - min(xs), chame com leituras e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A diferença max(xs) - min(xs) resume a dispersão máxima de uma lista."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a amplitude de leituras = [35, 90, 45, 70]."]},
                {"titulo": "Exemplo neutro", "exemplo": "def amp(vs):\n    return max(vs) - min(vs)\n\nprint(amp([10, 40, 20]))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina amplitude(xs), chame com leituras e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Amplitude calculada! Energia atual: {energia}.",
            "dicas": ["Retorne max(xs) - min(xs) e chame print(amplitude(leituras))."],
        },
        {
            "titulo": "Verificar se amplitude(leituras) <= limite (60)",
            "objetivo": "Use print(amplitude(leituras) <= limite) para exibir True ou False.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Comparar amplitude(leituras) com limite confirma se a variação está contida."]},
                {"titulo": "História e contexto", "paragrafos": ["Verifique se a amplitude está dentro de limite = 60."]},
                {"titulo": "Exemplo neutro", "exemplo": "def amp(vs):\n    return max(vs) - min(vs)\n\nprint(amp([10, 40, 20]) <= 50)"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba amplitude(leituras) <= limite usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Limite de amplitude verificado! Energia atual: {energia}.",
            "dicas": ["Escreva print(amplitude(leituras) <= limite)."],
        },
    ],
}
