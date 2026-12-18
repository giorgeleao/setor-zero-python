# -*- coding: utf-8 -*-
"""Fase 203 — Combinar duas listas com zip() para calcular produtos."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "quantidades": [4, 6, 3],
        "pesos": [5, 2, 10],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Calcule [q * p for q, p in zip(quantidades, pesos)] e exiba a lista com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "quantidades": [4, 6, 3],
        "pesos": [5, 2, 10],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba a soma dos produtos (sum(q * p for q, p in zip(quantidades, pesos))) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 203,
    "titulo": "Produto Ponderado",
    "conceito_logica": "Multiplicar pares de listas com zip() e somar resultados ponderados",
    "boas_vindas_aria": "Fase 203: multiplicar quantidade por peso em cada posição e somar tudo é a base de totais ponderados.",
    "missoes": [
        {
            "titulo": "Gerar lista de produtos q * p com zip(quantidades, pesos)",
            "objetivo": "Use print([q * p for q, p in zip(quantidades, pesos)]) para exibir cada produto.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Desempacotar q, p em zip(quantidades, pesos) permite calcular q * p para cada par correspondente."]},
                {"titulo": "História e contexto", "paragrafos": ["Multiplique quantidades = [4, 6, 3] por pesos = [5, 2, 10] posição por posição."]},
                {"titulo": "Exemplo neutro", "exemplo": "a = [2, 3]\nb = [4, 5]\nprint([x * y for x, y in zip(a, b)])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [q * p for q, p in zip(quantidades, pesos)] com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Produtos par a par calculados! Energia atual: {energia}.",
            "dicas": ["Escreva print([q * p for q, p in zip(quantidades, pesos)])."],
        },
        {
            "titulo": "Somar todos os produtos q * p com sum() e zip()",
            "objetivo": "Use print(sum(q * p for q, p in zip(quantidades, pesos))) para exibir o total.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar sum() sobre q * p para q, p in zip(...) soma todos os produtos em uma única expressão."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule o total ponderado somando q * p para todos os pares."]},
                {"titulo": "Exemplo neutro", "exemplo": "a = [2, 3]\nb = [4, 5]\nprint(sum(x * y for x, y in zip(a, b)))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(q * p for q, p in zip(quantidades, pesos)) com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Total ponderado calculado! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(q * p for q, p in zip(quantidades, pesos)))."],
        },
    ],
}
