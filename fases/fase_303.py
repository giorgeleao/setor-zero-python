# -*- coding: utf-8 -*-
"""Fase 303 — Combinar dicionários com o operador | e sobrescrita de chaves."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "padrao": {"tentativas": 3, "modo": "ECO"},
        "override": {"modo": "TURBO"},
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Combine padrao | override e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "padrao": {"tentativas": 3, "modo": "ECO"},
        "override": {"modo": "TURBO"},
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba (padrao | override)['modo'] com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 303,
    "titulo": "Mescla de Configs",
    "conceito_logica": "Mesclar dicionários com | mantendo padrões e aplicando sobrescritas",
    "boas_vindas_aria": "Fase 303: em padrao | override, as chaves da direita prevalecem sobre as da esquerda.",
    "missoes": [
        {
            "titulo": "Mesclar padrao e override com padrao | override",
            "objetivo": "Use print(padrao | override) para exibir a configuração mesclada.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O operador | cria um novo dicionário unindo padrao e override, onde override sobrescreve chaves repetidas."]},
                {"titulo": "História e contexto", "paragrafos": ["Mescle padrao = {\"tentativas\": 3, \"modo\": \"ECO\"} com override = {\"modo\": \"TURBO\"}."]},
                {"titulo": "Exemplo neutro", "exemplo": 'a = {"x": 1, "y": 2}\nb = {"y": 9}\nprint(a | b)'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba padrao | override usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Configurações mescladas com |! Energia atual: {energia}.",
            "dicas": ["Escreva print(padrao | override)."],
        },
        {
            "titulo": "Consultar o valor final de 'modo' após mesclar",
            "objetivo": "Use print((padrao | override)[\"modo\"]) para exibir o modo ativo.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Acessar [\"modo\"] sobre (padrao | override) confirma qual valor prevaleceu."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre o valor final da chave \"modo\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'a = {"x": 1, "y": 2}\nb = {"y": 9}\nprint((a | b)["y"])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba (padrao | override)[\"modo\"] usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Modo final consultado! Energia atual: {energia}.",
            "dicas": ["Escreva print((padrao | override)[\"modo\"])."],
        },
    ],
}
