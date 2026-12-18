# -*- coding: utf-8 -*-
"""Fase 485 — Calcular produto escalar com zip() em função."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "u": [2, 3, 4], "v": [10, 20, 30]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina dot(a, b) retornando sum(x * y for x, y in zip(a, b)), chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "u": [2, 3, 4], "v": [10, 20, 30]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba [x * y for x, y in zip(u, v)] com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 485,
    "titulo": "Produto Vetorial",
    "conceito_logica": "Calcular soma de produtos pareados com zip() em função",
    "boas_vindas_aria": "Fase 485: dot() pondera cada componente de u pelo fator correspondente em v.",
    "missoes": [
        {
            "titulo": "Criar dot(a, b) e calcular o produto escalar de u e v",
            "objetivo": "Defina dot(a, b) retornando sum(x * y for x, y in zip(a, b)), chame e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Combinar zip(a, b) com sum() calcula o produto escalar de forma concisa."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule o produto escalar entre u = [2, 3, 4] e v = [10, 20, 30]."]},
                {"titulo": "Exemplo neutro", "exemplo": "def produto(a, b):\n    return sum(x * y for x, y in zip(a, b))\n\nprint(produto([1, 2], [3, 4]))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina dot(a, b), chame e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Produto escalar calculado! Energia atual: {energia}.",
            "dicas": ["Retorne sum(x * y for x, y in zip(a, b)) e chame print(dot(u, v))."],
        },
        {
            "titulo": "Exibir os produtos parciais [x * y for x, y in zip(u, v)]",
            "objetivo": "Use print([x * y for x, y in zip(u, v)]) para exibir os produtos.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Inspecionar cada termo x * y ajuda a identificar qual eixo puxou o total."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre os produtos parciais de u e v."]},
                {"titulo": "Exemplo neutro", "exemplo": "a, b = [1, 2], [3, 4]\nprint([x * y for x, y in zip(a, b)])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [x * y for x, y in zip(u, v)] usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Produtos parciais exibidos! Energia atual: {energia}.",
            "dicas": ["Escreva print([x * y for x, y in zip(u, v)])."],
        },
    ],
}
