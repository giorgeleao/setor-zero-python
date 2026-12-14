# -*- coding: utf-8 -*-
"""Fase 47 — Ordenar dicionários por chave específica com sorted(..., key=lambda ...)."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "unidades": [
            {"nome": "U2", "carga": 40},
            {"nome": "U1", "carga": 95},
            {"nome": "U3", "carga": 70},
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Ordene unidades pela chave 'carga' com sorted(..., key=lambda u: u['carga']) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "unidades": [
            {"nome": "U2", "carga": 40},
            {"nome": "U1", "carga": 95},
            {"nome": "U3", "carga": 70},
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Ordene unidades da maior carga para a menor com reverse=True e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 47,
    "titulo": "Ranking de Unidades",
    "conceito_logica": "Ordenar dicionários por atributo com sorted(..., key=lambda ...)",
    "boas_vindas_aria": "Fase 47: o parâmetro key=lambda ensina o sorted() a comparar pelo campo que você escolher.",
    "missoes": [
        {
            "titulo": "Ordenar unidades por carga crescente",
            "objetivo": "Use sorted(unidades, key=lambda u: u[\"carga\"]) e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Uma função rápida lambda u: u[\"chave\"] indica qual campo de cada dicionário será usado para ordenar."]},
                {"titulo": "História e contexto", "paragrafos": ["A lista unidades guarda dicionários com \"nome\" e \"carga\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'itens = [{"p": 30}, {"p": 10}]\nprint(sorted(itens, key=lambda x: x["p"]))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Ordene unidades por \"carga\" e imprima com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Unidades ordenadas por carga! Energia atual: {energia}.",
            "dicas": ["Use key=lambda u: u[\"carga\"] dentro de sorted()."],
        },
        {
            "titulo": "Gerar ranking da maior carga para a menor",
            "objetivo": "Use sorted(unidades, key=lambda u: u[\"carga\"], reverse=True) e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Combinar key=lambda com reverse=True cria rankings do maior para o menor."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre as unidades começando pela de maior carga."]},
                {"titulo": "Exemplo neutro", "exemplo": 'itens = [{"p": 30}, {"p": 10}]\nprint(sorted(itens, key=lambda x: x["p"], reverse=True))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba unidades ordenadas de forma decrescente por \"carga\" com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Ranking concluído! Energia atual: {energia}.",
            "dicas": ["Adicione reverse=True após key=lambda u: u[\"carga\"]."],
        },
    ],
}