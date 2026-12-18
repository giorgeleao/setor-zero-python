# -*- coding: utf-8 -*-
"""Fase 182 — Combinar e atualizar dicionários com .update() ou |."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "base": {"Norte": 50, "Sul": 40},
        "novos": {"Sul": 75, "Leste": 60},
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Combine base e novos usando 'base | novos' (ou .update()) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "base": {"Norte": 50, "Sul": 40},
        "novos": {"Sul": 75, "Leste": 60},
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Combine base e novos e exiba a soma dos valores resultantes com sum(...) e print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 182,
    "titulo": "Mescla de Mapas",
    "conceito_logica": "Mesclar dicionários com | (priorizando a direita) e somar valores finais",
    "boas_vindas_aria": "Fase 182: ao mesclar dicionários com |, as chaves repetidas assumem o valor do mapa à direita.",
    "missoes": [
        {
            "titulo": "Mesclar base e novos com o operador |",
            "objetivo": "Use print(base | novos) para exibir o dicionário mesclado.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O operador | une dois dicionários em um novo, substituindo chaves iguais pelo valor do dicionário da direita."]},
                {"titulo": "História e contexto", "paragrafos": ["Mescle base = {\"Norte\": 50, \"Sul\": 40} com novos = {\"Sul\": 75, \"Leste\": 60}."]},
                {"titulo": "Exemplo neutro", "exemplo": 'd1 = {"a": 10, "b": 20}\nd2 = {"b": 30, "c": 40}\nprint(d1 | d2)'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba base | novos usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Mapas mesclados com sucesso! Energia atual: {energia}.",
            "dicas": ["Escreva print(base | novos)."],
        },
        {
            "titulo": "Somar valores do dicionário mesclado base | novos",
            "objetivo": "Use print(sum((base | novos).values())) para exibir o total.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Acessar .values() no dicionário mesclado permite somar apenas os valores atualizados de cada chave."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a soma dos valores após mesclar base e novos."]},
                {"titulo": "Exemplo neutro", "exemplo": 'd1 = {"a": 10, "b": 20}\nd2 = {"b": 30, "c": 40}\nprint(sum((d1 | d2).values()))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum((base | novos).values()) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Soma do mapa mesclado calculada! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum((base | novos).values()))."],
        },
    ],
}
