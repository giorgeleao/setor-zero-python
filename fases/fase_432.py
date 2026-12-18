# -*- coding: utf-8 -*-
"""Fase 432 — Calcular amplitude de série numérica em função."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "amostras": [18, 42, 12, 65]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina amplitude(xs) retornando max(xs) - min(xs), chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "amostras": [18, 42, 12, 65]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba min(amostras) e max(amostras) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 432,
    "titulo": "Amplitude de Canal",
    "conceito_logica": "Medir dispersão total com max(xs) - min(xs) dentro de função",
    "boas_vindas_aria": "Fase 432: amplitude() mostra o salto entre o piso e o pico da série.",
    "missoes": [
        {
            "titulo": "Criar amplitude(xs) e calcular sobre amostras",
            "objetivo": "Defina amplitude(xs) retornando max(xs) - min(xs), chame e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A amplitude mede a distância entre o maior e o menor valor de uma lista."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a amplitude de amostras = [18, 42, 12, 65]."]},
                {"titulo": "Exemplo neutro", "exemplo": "def amp(vs):\n    return max(vs) - min(vs)\n\nprint(amp([4, 15, 9]))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina amplitude(xs), chame e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Amplitude calculada! Energia atual: {energia}.",
            "dicas": ["Retorne max(xs) - min(xs) e chame print(amplitude(amostras))."],
        },
        {
            "titulo": "Exibir o menor e o maior valor de amostras",
            "objetivo": "Use print(min(amostras), max(amostras)) para exibir os extremos.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Conferir min() e max() lado a lado ajuda a auditar os limites da leitura."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre o piso e o pico de amostras."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [4, 15, 9]\nprint(min(xs), max(xs))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba min(amostras), max(amostras) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Extremos exibidos! Energia atual: {energia}.",
            "dicas": ["Escreva print(min(amostras), max(amostras))."],
        },
    ],
}
