# -*- coding: utf-8 -*-
"""Fase 392 — Calcular média ponderada usando zip() em função."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "notas": [80, 100],
        "pesos": [1, 3],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina media_pond(vs, ps) retornando sum(v * p for v, p in zip(vs, ps)) / sum(ps), chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "notas": [80, 100],
        "pesos": [1, 3],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sum(pesos) com print() para conferir o denominador."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 392,
    "titulo": "Média Ponderada",
    "conceito_logica": "Calcular soma(v * p) / soma(p) com zip() dentro de função",
    "boas_vindas_aria": "Fase 392: media_pond() valoriza os canais com maior peso operacional.",
    "missoes": [
        {
            "titulo": "Criar media_pond(vs, ps) e calcular para notas e pesos",
            "objetivo": "Defina media_pond(vs, ps) retornando sum(v * p for v, p in zip(vs, ps)) / sum(ps), chame e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A média ponderada divide a soma de v * p pela soma dos pesos p."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a média ponderada de notas = [80, 100] com pesos = [1, 3]."]},
                {"titulo": "Exemplo neutro", "exemplo": "def mp(a, b):\n    return sum(x * y for x, y in zip(a, b)) / sum(b)\n\nprint(mp([50, 90], [1, 1]))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina media_pond(vs, ps), chame e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Média ponderada calculada! Energia atual: {energia}.",
            "dicas": ["Retorne sum(v * p for v, p in zip(vs, ps)) / sum(ps) e chame print(media_pond(notas, pesos))."],
        },
        {
            "titulo": "Exibir a soma dos pesos com sum(pesos)",
            "objetivo": "Use print(sum(pesos)) para exibir o denominador.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Conferir sum(pesos) garante que o denominador não seja zero."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre a soma de pesos = [1, 3]."]},
                {"titulo": "Exemplo neutro", "exemplo": "ps = [2, 4]\nprint(sum(ps))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(pesos) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Denominador conferido! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(pesos))."],
        },
    ],
}
