# -*- coding: utf-8 -*-
"""Fase 42 — Ler chaves opcionais de dicionários com .get()."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "config": {"modo": "Turbo"}}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Use config.get(...) para ler uma chave com valor padrão e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "config": {"modo": "Turbo"}}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Leia 'modo' usando config.get('modo', 'Padrao') e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 42,
    "titulo": "Leitura Segura",
    "conceito_logica": "Evitar KeyError em dicionários usando .get(chave, padrao)",
    "boas_vindas_aria": "Fase 42: .get() evita erro quando uma chave ainda não existe no dicionário.",
    "missoes": [
        {
            "titulo": "Ler chave ausente com valor padrão",
            "objetivo": "Use print(config.get(\"limite\", 100)) para ler uma chave inexistente com fallback.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O método dicionario.get(chave, padrao) devolve o valor da chave se ela existir, ou o valor padrão caso contrário."]},
                {"titulo": "História e contexto", "paragrafos": ["O dicionário config = {\"modo\": \"Turbo\"} ainda não tem a chave \"limite\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'dados = {"a": 1}\nprint(dados.get("b", 0))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Use config.get(\"limite\", 100) e imprima com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Fallback lido com segurança! Energia atual: {energia}.",
            "dicas": ["Use config.get(\"limite\", 100) dentro de print()."],
        },
        {
            "titulo": "Ler chave existente com .get()",
            "objetivo": "Use print(config.get(\"modo\", \"Normal\")) para obter o modo atual.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Quando a chave existe no dicionário, .get() retorna o valor armazenado nela."]},
                {"titulo": "História e contexto", "paragrafos": ["Consulte a chave \"modo\" em config usando .get()."]},
                {"titulo": "Exemplo neutro", "exemplo": 'dados = {"a": 1}\nprint(dados.get("a", 0))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba config.get(\"modo\", \"Normal\") com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Modo consultado com .get()! Energia atual: {energia}.",
            "dicas": ["Escreva print(config.get(\"modo\", \"Normal\"))."],
        },
    ],
}