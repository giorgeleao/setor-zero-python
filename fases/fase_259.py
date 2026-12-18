# -*- coding: utf-8 -*-
"""Fase 259 — Verificar pertinência em coleções com o operador in."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "config": {"modo": "AUTO", "porta": 8080},
        "chave": "porta",
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Verifique chave in config e exiba True ou False com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "config": {"modo": "AUTO", "porta": 8080},
        "chave": "timeout",
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Verifique chave not in config e exiba True ou False com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 259,
    "titulo": "Presença no Mapa",
    "conceito_logica": "Testar existência e ausência de chaves com in e not in",
    "boas_vindas_aria": "Fase 259: testar 'chave in config' confirma a presença antes de acessar o valor.",
    "missoes": [
        {
            "titulo": "Verificar se chave ('porta') existe em config com in",
            "objetivo": "Use print(chave in config) para exibir True ou False.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Em dicionários, o operador in verifica se a chave existe no mapa."]},
                {"titulo": "História e contexto", "paragrafos": ["Confira se chave = \"porta\" está presente em config."]},
                {"titulo": "Exemplo neutro", "exemplo": 'd = {"a": 1}\nprint("a" in d)'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba chave in config usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Existência de chave verificada! Energia atual: {energia}.",
            "dicas": ["Escreva print(chave in config)."],
        },
        {
            "titulo": "Verificar se chave ('timeout') está ausente em config com not in",
            "objetivo": "Use print(chave not in config) para exibir True ou False.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O operador not in retorna True quando a chave não consta em config."]},
                {"titulo": "História e contexto", "paragrafos": ["Confira se chave = \"timeout\" não está em config."]},
                {"titulo": "Exemplo neutro", "exemplo": 'd = {"a": 1}\nprint("b" not in d)'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba chave not in config usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Ausência de chave verificada! Energia atual: {energia}.",
            "dicas": ["Escreva print(chave not in config)."],
        },
    ],
}
