# -*- coding: utf-8 -*-
"""Fase 358 — Construir dicionários a partir de pares em função."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "pares": [("N1", 10), ("N2", 25), ("N3", 40)],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina para_mapa(ps) retornando dict(ps), chame com pares e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "pares": [("N1", 10), ("N2", 25), ("N3", 40)],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba para_mapa(pares)['N3'] com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 358,
    "titulo": "Mapa de Pares",
    "conceito_logica": "Converter sequências de tuplas (chave, valor) em dicionário com dict()",
    "boas_vindas_aria": "Fase 358: dict(pares) transforma pares ordenados em consulta direta por chave.",
    "missoes": [
        {
            "titulo": "Criar para_mapa(ps) e converter pares em dicionário",
            "objetivo": "Defina para_mapa(ps) retornando dict(ps), chame com pares e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Passar uma lista de tuplas (chave, valor) para dict() cria o dicionário correspondente."]},
                {"titulo": "História e contexto", "paragrafos": ["Converta pares = [(\"N1\", 10), (\"N2\", 25), (\"N3\", 40)] em mapa."]},
                {"titulo": "Exemplo neutro", "exemplo": 'def mapa(ls):\n    return dict(ls)\n\nprint(mapa([("A", 1), ("B", 2)]))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina para_mapa(ps), chame com pares e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Mapa construído a partir dos pares! Energia atual: {energia}.",
            "dicas": ["Retorne dict(ps) e chame print(para_mapa(pares))."],
        },
        {
            "titulo": "Consultar o valor de 'N3' via para_mapa(pares)",
            "objetivo": "Use print(para_mapa(pares)[\"N3\"]) para exibir o valor.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Após converter com para_mapa(pares), o acesso por chave recupera o valor de \"N3\"."]},
                {"titulo": "História e contexto", "paragrafos": ["Consulte o valor associado a \"N3\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'def mapa(ls):\n    return dict(ls)\n\nprint(mapa([("A", 1), ("B", 2)])["B"])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba para_mapa(pares)[\"N3\"] usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Valor de 'N3' consultado! Energia atual: {energia}.",
            "dicas": ["Escreva print(para_mapa(pares)[\"N3\"])."],
        },
    ],
}
