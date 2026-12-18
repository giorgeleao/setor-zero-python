# -*- coding: utf-8 -*-
"""Fase 255 — Calcular quociente e resto simultaneamente com divmod()."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "total": 125, "lote": 30}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Use divmod(total, lote) e exiba a tupla (lotes_cheios, sobra) com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "total": 125, "lote": 30}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Desempacote lotes, sobra = divmod(total, lote) e exiba sobra com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 255,
    "titulo": "Lote e Sobra",
    "conceito_logica": "Obter divisão inteira e resto em uma operação com divmod()",
    "boas_vindas_aria": "Fase 255: divmod(total, lote) entrega (quociente, resto) de uma só vez.",
    "missoes": [
        {
            "titulo": "Calcular (lotes, sobra) com divmod(total, lote)",
            "objetivo": "Use print(divmod(total, lote)) para exibir quociente e resto.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A função divmod(a, b) retorna a tupla (a // b, a % b) em uma única chamada."]},
                {"titulo": "História e contexto", "paragrafos": ["Divida total = 125 em lotes de 30 e veja quantos lotes cheios e qual a sobra."]},
                {"titulo": "Exemplo neutro", "exemplo": "print(divmod(25, 6))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba divmod(total, lote) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Quociente e resto calculados com divmod()! Energia atual: {energia}.",
            "dicas": ["Escreva print(divmod(total, lote))."],
        },
        {
            "titulo": "Desempacotar lotes, sobra = divmod(total, lote) e exibir sobra",
            "objetivo": "Faça lotes, sobra = divmod(total, lote) e exiba print(sobra).",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Desempacotar lotes, sobra = divmod(total, lote) separa cada parte em variável própria."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre apenas a sobra após dividir total em lotes."]},
                {"titulo": "Exemplo neutro", "exemplo": "q, r = divmod(25, 6)\nprint(r)"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Desempacote lotes, sobra = divmod(total, lote) e imprima sobra com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Sobra extraída com sucesso! Energia atual: {energia}.",
            "dicas": ["Faça lotes, sobra = divmod(total, lote) e chame print(sobra)."],
        },
    ],
}
