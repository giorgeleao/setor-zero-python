# -*- coding: utf-8 -*-
"""Fase 225 — Remover duplicatas preservando a ordem com dict.fromkeys()."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "rotas": ["R1", "R2", "R1", "R3", "R2"],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba list(dict.fromkeys(rotas)) com print() para remover duplicatas mantendo a ordem."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "rotas": ["R1", "R2", "R1", "R3", "R2"],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba len(list(dict.fromkeys(rotas))) com print() para mostrar quantas rotas únicas existem."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 225,
    "titulo": "Ordem Sem Repetição",
    "conceito_logica": "Eliminar itens repetidos preservando a ordem original com dict.fromkeys()",
    "boas_vindas_aria": "Fase 225: dict.fromkeys(lista) mantém apenas a primeira ocorrência de cada item na ordem em que apareceu.",
    "missoes": [
        {
            "titulo": "Remover duplicatas de rotas mantendo ordem com dict.fromkeys()",
            "objetivo": "Use print(list(dict.fromkeys(rotas))) para exibir as rotas únicas em ordem.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Como chaves de dicionário não repetem e preservam a ordem de inserção, list(dict.fromkeys(rotas)) limpa duplicatas sem embaralhar."]},
                {"titulo": "História e contexto", "paragrafos": ["Remova duplicatas de rotas = [\"R1\", \"R2\", \"R1\", \"R3\", \"R2\"] preservando a ordem."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["a", "b", "a", "c"]\nprint(list(dict.fromkeys(xs)))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba list(dict.fromkeys(rotas)) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Duplicatas removidas mantendo a ordem! Energia atual: {energia}.",
            "dicas": ["Escreva print(list(dict.fromkeys(rotas)))."],
        },
        {
            "titulo": "Contar quantas rotas únicas existem em rotas",
            "objetivo": "Use print(len(list(dict.fromkeys(rotas)))) para exibir a quantidade.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar len() sobre a lista sem duplicatas informa quantos elementos distintos existem."]},
                {"titulo": "História e contexto", "paragrafos": ["Informe quantas rotas distintas existem em rotas."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["a", "b", "a", "c"]\nprint(len(list(dict.fromkeys(xs))))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba len(list(dict.fromkeys(rotas))) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Quantidade de rotas únicas exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(len(list(dict.fromkeys(rotas))))."],
        },
    ],
}
