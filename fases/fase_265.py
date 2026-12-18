# -*- coding: utf-8 -*-
"""Fase 265 — Inspecionar chaves e valores de dicionários com .keys() e .values()."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "cotas": {"Norte": 30, "Sul": 45, "Leste": 25},
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sorted(cotas.keys()) com print() para mostrar as chaves em ordem."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "cotas": {"Norte": 30, "Sul": 45, "Leste": 25},
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sum(cotas.values()) com print() para somar todas as cotas."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 265,
    "titulo": "Chaves e Valores",
    "conceito_logica": "Ordenar chaves com .keys() e agregar valores com .values()",
    "boas_vindas_aria": "Fase 265: .keys() expõe os rótulos do mapa e .values() entrega os números prontos para sum().",
    "missoes": [
        {
            "titulo": "Exibir chaves de cotas em ordem com sorted(cotas.keys())",
            "objetivo": "Use print(sorted(cotas.keys())) para exibir as chaves ordenadas.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O método .keys() devolve uma visão das chaves; sorted() ordena esses nomes alfabeticamente."]},
                {"titulo": "História e contexto", "paragrafos": ["Liste as chaves de cotas = {\"Norte\": 30, \"Sul\": 45, \"Leste\": 25} em ordem."]},
                {"titulo": "Exemplo neutro", "exemplo": 'd = {"b": 1, "a": 2}\nprint(sorted(d.keys()))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sorted(cotas.keys()) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Chaves ordenadas exibidas! Energia atual: {energia}.",
            "dicas": ["Escreva print(sorted(cotas.keys()))."],
        },
        {
            "titulo": "Somar valores de cotas com sum(cotas.values())",
            "objetivo": "Use print(sum(cotas.values())) para exibir a soma total.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Passar cotas.values() diretamente para sum() soma todos os valores do dicionário."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a soma de todas as cotas."]},
                {"titulo": "Exemplo neutro", "exemplo": 'd = {"b": 10, "a": 20}\nprint(sum(d.values()))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(cotas.values()) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Soma das cotas calculada! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(cotas.values()))."],
        },
    ],
}
