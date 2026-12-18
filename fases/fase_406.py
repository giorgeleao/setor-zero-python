# -*- coding: utf-8 -*-
"""Fase 406 — Combinar enumerate() e desempacotamento de pares."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "pares": [("N1", 40), ("N2", 60), ("N3", 20)],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba [f'{i}:{cod}={val}' for i, (cod, val) in enumerate(pares, start=1)] com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "pares": [("N1", 40), ("N2", 60), ("N3", 20)],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sum(val for _, val in pares) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 406,
    "titulo": "Leitura Estruturada",
    "conceito_logica": "Desempacotar tuplas dentro de enumerate() e somar colunas",
    "boas_vindas_aria": "Fase 406: i, (cod, val) mantém o índice e os dois campos legíveis na mesma linha.",
    "missoes": [
        {
            "titulo": "Formatar linhas 'i:cod=val' com enumerate() e desempacotamento",
            "objetivo": "Use print([f\"{i}:{cod}={val}\" for i, (cod, val) in enumerate(pares, start=1)]) para exibir.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Desempacotar i, (cod, val) em enumerate() evita índices numéricos soltos."]},
                {"titulo": "História e contexto", "paragrafos": ["Formate cada par de pares com sua posição base 1."]},
                {"titulo": "Exemplo neutro", "exemplo": 'ls = [("A", 1), ("B", 2)]\nprint([f"{i}:{k}={v}" for i, (k, v) in enumerate(ls, start=1)])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba a lista formatada usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Linhas estruturadas exibidas! Energia atual: {energia}.",
            "dicas": ["Escreva print([f\"{i}:{cod}={val}\" for i, (cod, val) in enumerate(pares, start=1)])."],
        },
        {
            "titulo": "Somar apenas o segundo campo (val) de pares",
            "objetivo": "Use print(sum(val for _, val in pares)) para exibir o total.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Usar _ para ignorar o código foca a soma no valor numérico."]},
                {"titulo": "História e contexto", "paragrafos": ["Some todos os valores de pares."]},
                {"titulo": "Exemplo neutro", "exemplo": 'ls = [("A", 1), ("B", 2)]\nprint(sum(v for _, v in ls))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(val for _, val in pares) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Total dos valores calculado! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(val for _, val in pares))."],
        },
    ],
}
