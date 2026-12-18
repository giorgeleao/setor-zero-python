# -*- coding: utf-8 -*-
"""Fase 235 — Consultar chaves em dicionários com valor padrão via .get()."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "portas": {"P1": 80, "P2": 90},
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Use portas.get('P3', 0) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "portas": {"P1": 80, "P2": 90},
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Some portas.get('P1', 0) + portas.get('P3', 50) e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 235,
    "titulo": "Consulta Segura",
    "conceito_logica": "Evitar KeyError usando .get(chave, padrao) em dicionários",
    "boas_vindas_aria": "Fase 235: .get(chave, padrao) devolve o padrão quando a chave ainda não existe no dicionário.",
    "missoes": [
        {
            "titulo": "Consultar chave ausente 'P3' com padrão 0 via portas.get('P3', 0)",
            "objetivo": "Use print(portas.get(\"P3\", 0)) para exibir o valor padrão.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Quando \"P3\" não está em portas, portas.get(\"P3\", 0) retorna 0 sem lançar KeyError."]},
                {"titulo": "História e contexto", "paragrafos": ["Consulte \"P3\" em portas = {\"P1\": 80, \"P2\": 90} usando 0 como valor padrão."]},
                {"titulo": "Exemplo neutro", "exemplo": 'd = {"x": 10}\nprint(d.get("y", 0))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba portas.get(\"P3\", 0) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Consulta segura com .get() realizada! Energia atual: {energia}.",
            "dicas": ["Escreva print(portas.get(\"P3\", 0))."],
        },
        {
            "titulo": "Somar portas.get('P1', 0) + portas.get('P3', 50)",
            "objetivo": "Use print(portas.get(\"P1\", 0) + portas.get(\"P3\", 50)) para exibir a soma.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Combinar chamadas a .get() com valores padrão permite somar chaves existentes e ausentes com segurança."]},
                {"titulo": "História e contexto", "paragrafos": ["Some \"P1\" (padrão 0) com \"P3\" (padrão 50) em portas."]},
                {"titulo": "Exemplo neutro", "exemplo": 'd = {"x": 10}\nprint(d.get("x", 0) + d.get("y", 25))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba portas.get(\"P1\", 0) + portas.get(\"P3\", 50) com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Soma com .get() calculada! Energia atual: {energia}.",
            "dicas": ["Escreva print(portas.get(\"P1\", 0) + portas.get(\"P3\", 50))."],
        },
    ],
}
