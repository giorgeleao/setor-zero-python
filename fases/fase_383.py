# -*- coding: utf-8 -*-
"""Fase 383 — Consultar chaves opcionais em dicionários com .get()."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "config": {"modo": "auto", "canal": 3}}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba config.get('timeout', 30) com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "config": {"modo": "auto", "canal": 3}}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba config.get('canal', 0) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 383,
    "titulo": "Leitura Segura",
    "conceito_logica": "Evitar KeyError usando .get(chave, padrao) em dicionários",
    "boas_vindas_aria": "Fase 383: .get() devolve um valor padrão quando a chave ainda não foi definida.",
    "missoes": [
        {
            "titulo": "Consultar chave ausente 'timeout' com padrão 30",
            "objetivo": "Use print(config.get(\"timeout\", 30)) para exibir o valor padrão.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Quando \"timeout\" não existe em config, .get(\"timeout\", 30) retorna 30 sem erro."]},
                {"titulo": "História e contexto", "paragrafos": ["Leia \"timeout\" de config usando 30 como fallback."]},
                {"titulo": "Exemplo neutro", "exemplo": 'd = {"a": 1}\nprint(d.get("b", 9))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba config.get(\"timeout\", 30) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Fallback de 'timeout' aplicado! Energia atual: {energia}.",
            "dicas": ["Escreva print(config.get(\"timeout\", 30))."],
        },
        {
            "titulo": "Consultar chave existente 'canal' com padrão 0",
            "objetivo": "Use print(config.get(\"canal\", 0)) para exibir o canal ativo.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Quando a chave existe, .get() retorna o valor real armazenado no dicionário."]},
                {"titulo": "História e contexto", "paragrafos": ["Leia \"canal\" de config usando 0 como fallback."]},
                {"titulo": "Exemplo neutro", "exemplo": 'd = {"a": 1}\nprint(d.get("a", 9))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba config.get(\"canal\", 0) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Canal ativo consultado! Energia atual: {energia}.",
            "dicas": ["Escreva print(config.get(\"canal\", 0))."],
        },
    ],
}
