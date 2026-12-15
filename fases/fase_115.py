# -*- coding: utf-8 -*-
"""Fase 115 — Combinar dois dicionários com o operador |."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "base": {"modo": "auto", "nivel": 2},
        "override": {"nivel": 5, "turbo": True},
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Combine base e override com 'base | override' e exiba o dicionário resultante com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "base": {"modo": "auto", "nivel": 2},
        "override": {"nivel": 5, "turbo": True},
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba o valor final de 'nivel' após combinar base | override usando print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 115,
    "titulo": "Fusão de Configurações",
    "conceito_logica": "Mesclar dicionários com | (chaves da direita prevalecem em conflito)",
    "boas_vindas_aria": "Fase 115: o operador | une dicionários e deixa a chave da direita sobrescrever se houver empate.",
    "missoes": [
        {
            "titulo": "Unir base e override com o operador |",
            "objetivo": "Use print(base | override) para exibir a configuração mesclada.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O operador | entre dois dicionários cria um novo dicionário com as chaves de ambos; o da direita vence conflitos."]},
                {"titulo": "História e contexto", "paragrafos": ["Aplique override sobre base para atualizar a configuração da Cidade 03."]},
                {"titulo": "Exemplo neutro", "exemplo": 'd1 = {"a": 1, "b": 2}\nd2 = {"b": 9, "c": 3}\nprint(d1 | d2)'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Mescle base e override com | e imprima com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Configurações mescladas com |! Energia atual: {energia}.",
            "dicas": ["Escreva print(base | override)."],
        },
        {
            "titulo": "Consultar chave 'nivel' após fusão",
            "objetivo": "Faça cfg = base | override e exiba print(cfg[\"nivel\"]).",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Guardar a fusão em uma variável permite consultar qualquer chave já atualizada."]},
                {"titulo": "História e contexto", "paragrafos": ["Confira qual valor de \"nivel\" ficou após mesclar base e override."]},
                {"titulo": "Exemplo neutro", "exemplo": 'd1 = {"x": 1}\nd2 = {"x": 7}\nunido = d1 | d2\nprint(unido["x"])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Mescle base | override e exiba a chave \"nivel\" com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Valor final de 'nivel' conferido! Energia atual: {energia}.",
            "dicas": ["Faça cfg = base | override e depois print(cfg[\"nivel\"])."],
        },
    ],
}