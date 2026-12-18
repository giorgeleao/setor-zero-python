# -*- coding: utf-8 -*-
"""Fase 291 — Filtrar e contar códigos por prefixo com .startswith()."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "codigos": ["SZ-01", "OK-02", "SZ-03", "ER-04"],
        "prefixo": "SZ-",
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Filtre [c for c in codigos if c.startswith(prefixo)] e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "codigos": ["SZ-01", "OK-02", "SZ-03", "ER-04"],
        "prefixo": "SZ-",
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Conte quantos códigos começam com prefixo usando sum(1 for c in codigos if c.startswith(prefixo)) e print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 291,
    "titulo": "Filtro por Prefixo",
    "conceito_logica": "Selecionar e contar strings iniciadas por prefixo com .startswith()",
    "boas_vindas_aria": "Fase 291: .startswith(prefixo) isola códigos de um mesmo setor sem depender de fatiamento fixo.",
    "missoes": [
        {
            "titulo": "Filtrar códigos que começam com prefixo ('SZ-')",
            "objetivo": "Use print([c for c in codigos if c.startswith(prefixo)]) para exibir os códigos.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O método .startswith(prefixo) retorna True quando a string começa com o prefixo informado."]},
                {"titulo": "História e contexto", "paragrafos": ["Selecione de codigos os itens que começam com prefixo = \"SZ-\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["A-1", "B-2", "A-3"]\nprint([x for x in xs if x.startswith("A-")])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [c for c in codigos if c.startswith(prefixo)] usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Códigos filtrados por prefixo! Energia atual: {energia}.",
            "dicas": ["Escreva print([c for c in codigos if c.startswith(prefixo)])."],
        },
        {
            "titulo": "Contar quantos códigos começam com prefixo ('SZ-')",
            "objetivo": "Use print(sum(1 for c in codigos if c.startswith(prefixo))) para exibir a contagem.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Somar 1 para cada código que satisfaz c.startswith(prefixo) contabiliza o total do prefixo."]},
                {"titulo": "História e contexto", "paragrafos": ["Conte quantos códigos começam com \"SZ-\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["A-1", "B-2", "A-3"]\nprint(sum(1 for x in xs if x.startswith("A-")))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(1 for c in codigos if c.startswith(prefixo)) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Contagem por prefixo concluída! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(1 for c in codigos if c.startswith(prefixo)))."],
        },
    ],
}
