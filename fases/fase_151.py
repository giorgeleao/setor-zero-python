# -*- coding: utf-8 -*-
"""Fase 151 — Desempacotar tuplas aninhadas em laços for."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "rotas": [("R1", ("Norte", 45)), ("R2", ("Sul", 70))],
    }


def _ver_m1(arvore, saida, env, ini):
    linhas = [ln for ln in saida.splitlines() if ln.strip()]
    if len(linhas) < 2:
        return "Use for rota, (regiao, carga) in rotas: e exiba os campos com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "rotas": [("R1", ("Norte", 45)), ("R2", ("Sul", 70))],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Some as cargas aninhadas (sum(carga for _, (_, carga) in rotas)) e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 151,
    "titulo": "Rotas Aninhadas",
    "conceito_logica": "Desempacotar estruturas internas em for rota, (zona, val) in seq:",
    "boas_vindas_aria": "Fase 151: bem-vindo à Cidade 04! Desempacotar parênteses internos abre tuplas dentro de tuplas.",
    "missoes": [
        {
            "titulo": "Desempacotar rota, (regiao, carga) em rotas",
            "objetivo": "Use for rota, (regiao, carga) in rotas: e exiba os valores com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Colocar parênteses no desempacotamento (regiao, carga) extrai valores de uma tupla interna de uma só vez."]},
                {"titulo": "História e contexto", "paragrafos": ["A lista rotas traz tuplas onde o segundo elemento é outra tupla com região e carga."]},
                {"titulo": "Exemplo neutro", "exemplo": 'pares = [("A", (10, 20)), ("B", (30, 40))]\nfor cod, (x, y) in pares:\n    print(cod, x, y)'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Desempacote rota, (regiao, carga) in rotas e imprima com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Estrutura aninhada desempacotada! Energia atual: {energia}.",
            "dicas": ["Use for rota, (regiao, carga) in rotas: e chame print(rota, regiao, carga)."],
        },
        {
            "titulo": "Somar cargas de tuplas aninhadas em rotas",
            "objetivo": "Use print(sum(carga for _, (_, carga) in rotas)) para somar as cargas.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Usar _ para ignorar o que não entra na conta mantém a expressão de soma limpa."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a soma de todas as cargas dentro de rotas."]},
                {"titulo": "Exemplo neutro", "exemplo": 'pares = [("A", (10, 20)), ("B", (30, 40))]\nprint(sum(y for _, (_, y) in pares))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Some as cargas aninhadas de rotas e exiba com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Soma aninhada concluída! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(carga for _, (_, carga) in rotas))."],
        },
    ],
}
