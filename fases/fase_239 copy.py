# -*- coding: utf-8 -*-
"""Fase 239 — Calcular média de sequências por meio de função."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "amostras": [60, 80, 70, 90]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina media(xs) retornando sum(xs) / len(xs), chame com amostras e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "amostras": [60, 80, 70, 90], "corte": 75}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba media(amostras) >= corte usando print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 239,
    "titulo": "Média em Função",
    "conceito_logica": "Calcular média aritmética com sum(xs) / len(xs) dentro de função",
    "boas_vindas_aria": "Fase 239: encapsular sum(xs) / len(xs) em uma função evita repetir a fórmula da média pelo código.",
    "missoes": [
        {
            "titulo": "Definir media(xs) retornando sum(xs) / len(xs) e aplicar em amostras",
            "objetivo": "Defina media(xs) retornando sum(xs) / len(xs), chame com amostras e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Dividir sum(xs) por len(xs) dentro de media(xs) calcula a média aritmética dos elementos de xs."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a média de amostras = [60, 80, 70, 90] usando a função media(xs)."]},
                {"titulo": "Exemplo neutro", "exemplo": "def calc_media(vals):\n    return sum(vals) / len(vals)\n\nprint(calc_media([10, 20, 30]))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina media(xs), chame com amostras e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Média calculada por função! Energia atual: {energia}.",
            "dicas": ["Retorne sum(xs) / len(xs) na função e imprima media(amostras)."],
        },
        {
            "titulo": "Comparar media(amostras) >= corte (75) com print()",
            "objetivo": "Use print(media(amostras) >= corte) para exibir True ou False.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Comparar o resultado de media(amostras) com corte valida se a média atingiu o patamar esperado."]},
                {"titulo": "História e contexto", "paragrafos": ["Verifique se a média de amostras é maior ou igual a corte = 75."]},
                {"titulo": "Exemplo neutro", "exemplo": "def calc_media(vals):\n    return sum(vals) / len(vals)\n\nprint(calc_media([20, 30]) >= 25)"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba media(amostras) >= corte usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Comparação da média com o corte concluída! Energia atual: {energia}.",
            "dicas": ["Escreva print(media(amostras) >= corte)."],
        },
    ],
}
