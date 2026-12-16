# -*- coding: utf-8 -*-
"""Fase 181 — Desempacotar tuplas de três campos em list comprehensions."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "linhas": [
            ("L1", 50, 20),
            ("L2", 80, 30),
            ("L3", 40, 10),
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Calcule [base + extra for _, base, extra in linhas] e exiba a lista com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "linhas": [
            ("L1", 50, 20),
            ("L2", 80, 30),
            ("L3", 40, 10),
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba os códigos 'cod' das linhas onde base + extra >= 70 usando list comprehension e print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 181,
    "titulo": "Triplas de Dados",
    "conceito_logica": "Desempacotar tuplas de três elementos em expressões e filtros",
    "boas_vindas_aria": "Fase 181: desempacotar tuplas de três valores direto no 'for' deixa cálculos e filtros enxutos.",
    "missoes": [
        {
            "titulo": "Calcular base + extra para cada tupla de linhas",
            "objetivo": "Use print([base + extra for _, base, extra in linhas]) para exibir os totais.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Em for _, base, extra in linhas, o sublinhado _ ignora o código e captura os dois números."]},
                {"titulo": "História e contexto", "paragrafos": ["Cada item de linhas tem (codigo, base, extra). Calcule base + extra de cada um."]},
                {"titulo": "Exemplo neutro", "exemplo": 'regs = [("A", 10, 5), ("B", 20, 10)]\nprint([x + y for _, x, y in regs])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [base + extra for _, base, extra in linhas] com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Totais de base + extra calculados! Energia atual: {energia}.",
            "dicas": ["Escreva print([base + extra for _, base, extra in linhas])."],
        },
        {
            "titulo": "Listar códigos das linhas com base + extra >= 70",
            "objetivo": "Use print([cod for cod, base, extra in linhas if base + extra >= 70]) para exibir os códigos.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Desempacotar cod, base, extra permite testar base + extra no if e devolver cod."]},
                {"titulo": "História e contexto", "paragrafos": ["Selecione os códigos das linhas cuja soma base + extra seja >= 70."]},
                {"titulo": "Exemplo neutro", "exemplo": 'regs = [("A", 10, 5), ("B", 20, 20)]\nprint([c for c, x, y in regs if x + y >= 30])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [cod for cod, base, extra in linhas if base + extra >= 70] com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Códigos acima do limiar listados! Energia atual: {energia}.",
            "dicas": ["Escreva print([cod for cod, base, extra in linhas if base + extra >= 70])."],
        },
    ],
}
