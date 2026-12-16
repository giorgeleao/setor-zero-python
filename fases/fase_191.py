# -*- coding: utf-8 -*-
"""Fase 191 — Combinar enumerate() com desempacotamento de tuplas."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "pares": [("Norte", 40), ("Sul", 60)],
    }


def _ver_m1(arvore, saida, env, ini):
    linhas = [ln for ln in saida.splitlines() if ln.strip()]
    if len(linhas) < 2:
        return "Use for idx, (reg, val) in enumerate(pares): e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "pares": [("Norte", 40), ("Sul", 60)],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Calcule idx * val para cada item com enumerate(pares) e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 191,
    "titulo": "Índice e Par",
    "conceito_logica": "Extrair índice e elementos de tuplas simultaneamente com enumerate()",
    "boas_vindas_aria": "Fase 191: enumerate() junto de (reg, val) dá acesso ao índice e aos campos internos no mesmo passo.",
    "missoes": [
        {
            "titulo": "Percorrer pares com idx, (reg, val) em enumerate(pares)",
            "objetivo": "Use for idx, (reg, val) in enumerate(pares): e exiba idx, reg, val com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Colocar (reg, val) após idx em enumerate(pares) desempacota o índice e os dois campos da tupla de uma vez."]},
                {"titulo": "História e contexto", "paragrafos": ["A lista pares tem tuplas (regiao, valor). Exiba o índice junto de cada par."]},
                {"titulo": "Exemplo neutro", "exemplo": 'itens = [("A", 10), ("B", 20)]\nfor i, (k, v) in enumerate(itens):\n    print(i, k, v)'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Use for idx, (reg, val) in enumerate(pares): e imprima com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Índice e tupla desempacotados! Energia atual: {energia}.",
            "dicas": ["Use for idx, (reg, val) in enumerate(pares): e chame print(idx, reg, val)."],
        },
        {
            "titulo": "Gerar lista de idx * val com enumerate(pares)",
            "objetivo": "Use print([idx * val for idx, (_, val) in enumerate(pares)]) para exibir os produtos.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Combinar enumerate() em list comprehension permite usar o índice idx em cálculos por posição."]},
                {"titulo": "História e contexto", "paragrafos": ["Multiplique o índice idx pelo valor val de cada item em pares."]},
                {"titulo": "Exemplo neutro", "exemplo": 'itens = [("A", 10), ("B", 20)]\nprint([i * v for i, (_, v) in enumerate(itens)])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [idx * val for idx, (_, val) in enumerate(pares)] com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Produtos ponderados por índice calculados! Energia atual: {energia}.",
            "dicas": ["Escreva print([idx * val for idx, (_, val) in enumerate(pares)])."],
        },
    ],
}
