# -*- coding: utf-8 -*-
"""Fase 227 — Filtrar textos por prefixo com .startswith()."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "codigos": ["SET-01", "AUX-02", "SET-03", "AUX-04"],
        "prefixo": "SET-",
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
        "codigos": ["SET-01", "AUX-02", "SET-03", "AUX-04"],
        "prefixo": "SET-",
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Conte quantos itens em codigos começam com prefixo usando sum(1 for c in codigos if c.startswith(prefixo)) e print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 227,
    "titulo": "Filtro por Prefixo",
    "conceito_logica": "Selecionar e contar strings que iniciam com um prefixo usando .startswith()",
    "boas_vindas_aria": "Fase 227: .startswith(prefixo) identifica rapidamente códigos de um mesmo grupo.",
    "missoes": [
        {
            "titulo": "Filtrar itens de codigos que começam com prefixo ('SET-')",
            "objetivo": "Use print([c for c in codigos if c.startswith(prefixo)]) para exibir os códigos filtrados.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O método .startswith(prefixo) retorna True quando a string começa exatamente com o prefixo informado."]},
                {"titulo": "História e contexto", "paragrafos": ["Selecione de codigos os itens que começam com prefixo = \"SET-\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'ids = ["A-1", "B-2", "A-3"]\nprint([x for x in ids if x.startswith("A-")])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [c for c in codigos if c.startswith(prefixo)] usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Códigos filtrados por prefixo! Energia atual: {energia}.",
            "dicas": ["Escreva print([c for c in codigos if c.startswith(prefixo)])."],
        },
        {
            "titulo": "Contar quantos itens em codigos começam com prefixo ('SET-')",
            "objetivo": "Use print(sum(1 for c in codigos if c.startswith(prefixo))) para exibir a contagem.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Somar 1 para cada c que satisfaz c.startswith(prefixo) conta quantos códigos batem com o prefixo."]},
                {"titulo": "História e contexto", "paragrafos": ["Conte quantos códigos de codigos começam com \"SET-\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'ids = ["A-1", "B-2", "A-3"]\nprint(sum(1 for x in ids if x.startswith("A-")))'},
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
