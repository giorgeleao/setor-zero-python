# -*- coding: utf-8 -*-
"""Fase 324 — Calcular amplitude de valores em dicionário com min() e max()."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "tensoes": {"A": 110, "B": 127, "C": 95},
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Calcule max(tensoes.values()) - min(tensoes.values()) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "tensoes": {"A": 110, "B": 127, "C": 95},
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba round(sum(tensoes.values()) / len(tensoes), 1) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 324,
    "titulo": "Amplitude de Tensão",
    "conceito_logica": "Medir variação máxima e média sobre valores de dicionário com .values()",
    "boas_vindas_aria": "Fase 324: combinar max() e min() em .values() revela a amplitude térmica ou elétrica.",
    "missoes": [
        {
            "titulo": "Calcular amplitude de tensoes com max() - min()",
            "objetivo": "Use print(max(tensoes.values()) - min(tensoes.values())) para exibir a amplitude.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A diferença entre max(tensoes.values()) e min(tensoes.values()) mede a dispersão entre extremos."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a amplitude de tensoes = {\"A\": 110, \"B\": 127, \"C\": 95}."]},
                {"titulo": "Exemplo neutro", "exemplo": 'd = {"x": 10, "y": 25}\nprint(max(d.values()) - min(d.values()))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba max(tensoes.values()) - min(tensoes.values()) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Amplitude de tensões calculada! Energia atual: {energia}.",
            "dicas": ["Escreva print(max(tensoes.values()) - min(tensoes.values()))."],
        },
        {
            "titulo": "Calcular média arredondada das tensoes com 1 casa decimal",
            "objetivo": "Use print(round(sum(tensoes.values()) / len(tensoes), 1)) para exibir a média.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Dividir sum(tensoes.values()) por len(tensoes) e arredondar com round(..., 1) resume o nível médio."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a média das tensões registradas."]},
                {"titulo": "Exemplo neutro", "exemplo": 'd = {"x": 10, "y": 25}\nprint(round(sum(d.values()) / len(d), 1))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba round(sum(tensoes.values()) / len(tensoes), 1) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Média das tensões exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(round(sum(tensoes.values()) / len(tensoes), 1))."],
        },
    ],
}
