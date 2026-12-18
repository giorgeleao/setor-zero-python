# -*- coding: utf-8 -*-
"""Fase 476 — Achatar lista de listas com compreensão dupla."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "blocos": [[1, 2], [3, 4], [5]],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba [x for b in blocos for x in b] com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "blocos": [[1, 2], [3, 4], [5]],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sum(x for b in blocos for x in b) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 476,
    "titulo": "Fluxo Linear",
    "conceito_logica": "Achatar matrizes em sequência única com for encadeado em compreensão",
    "boas_vindas_aria": "Fase 476: [x for b in blocos for x in b] reúne todos os sub-blocos em uma fila.",
    "missoes": [
        {
            "titulo": "Achatar blocos em uma única lista ordenada de leitura",
            "objetivo": "Use print([x for b in blocos for x in b]) para exibir a lista.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Dois for na mesma compreensão percorrem cada sublista b e cada elemento x."]},
                {"titulo": "História e contexto", "paragrafos": ["Transforme blocos = [[1, 2], [3, 4], [5]] em uma lista única."]},
                {"titulo": "Exemplo neutro", "exemplo": "m = [[1, 2], [3]]\nprint([x for r in m for x in r])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [x for b in blocos for x in b] usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Blocos achatados! Energia atual: {energia}.",
            "dicas": ["Escreva print([x for b in blocos for x in b])."],
        },
        {
            "titulo": "Somar todos os elementos após o achatamento",
            "objetivo": "Use print(sum(x for b in blocos for x in b)) para exibir o total.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Usar for encadeado dentro de sum() soma todos os itens sem alocar lista extra."]},
                {"titulo": "História e contexto", "paragrafos": ["Some todos os números de blocos."]},
                {"titulo": "Exemplo neutro", "exemplo": "m = [[1, 2], [3]]\nprint(sum(x for r in m for x in r))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(x for b in blocos for x in b) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Soma linear calculada! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(x for b in blocos for x in b))."],
        },
    ],
}
