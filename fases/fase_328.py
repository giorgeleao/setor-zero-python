# -*- coding: utf-8 -*-
"""Fase 328 — Converter dicionário em lista de pares formatados em função."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "mapa": {"N1": 10, "N2": 20},
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina pares_fmt(d) retornando [f'{k}={v}' for k, v in d.items()], chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "mapa": {"N1": 10, "N2": 20},
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Una pares_fmt(mapa) com ', ' usando ', '.join(pares_fmt(mapa)) e print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 328,
    "titulo": "Pares Chave-Valor",
    "conceito_logica": "Formatar entradas de dicionário como 'k=v' em função e unir com .join()",
    "boas_vindas_aria": "Fase 328: pares_fmt() transforma mapas em strings 'k=v' prontas para logs.",
    "missoes": [
        {
            "titulo": "Criar pares_fmt(d) retornando lista de 'k=v'",
            "objetivo": "Defina pares_fmt(d) retornando [f\"{k}={v}\" for k, v in d.items()], chame com mapa e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A compreensão [f\"{k}={v}\" for k, v in d.items()] converte cada entrada do dicionário em uma string legível."]},
                {"titulo": "História e contexto", "paragrafos": ["Formate mapa = {\"N1\": 10, \"N2\": 20} como lista de pares."]},
                {"titulo": "Exemplo neutro", "exemplo": 'def fmt(m):\n    return [f"{k}={v}" for k, v in m.items()]\n\nprint(fmt({"A": 1}))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina pares_fmt(d), chame com mapa e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Pares formatados gerados! Energia atual: {energia}.",
            "dicas": ["Retorne [f\"{k}={v}\" for k, v in d.items()] e chame print(pares_fmt(mapa))."],
        },
        {
            "titulo": "Unir pares_fmt(mapa) com ', ' usando .join()",
            "objetivo": "Use print(\", \".join(pares_fmt(mapa))) para exibir a linha de pares.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Passar pares_fmt(mapa) para \", \".join(...) produz uma única linha de log."]},
                {"titulo": "História e contexto", "paragrafos": ["Junte os pares de mapa separados por vírgula e espaço."]},
                {"titulo": "Exemplo neutro", "exemplo": 'def fmt(m):\n    return [f"{k}={v}" for k, v in m.items()]\n\nprint(", ".join(fmt({"A": 1, "B": 2})))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba \", \".join(pares_fmt(mapa)) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Linha de pares exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(\", \".join(pares_fmt(mapa)))."],
        },
    ],
}
