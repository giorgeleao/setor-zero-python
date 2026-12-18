# -*- coding: utf-8 -*-
"""Fase 409 — Detectar quedas abaixo do piso com any() e zip()."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "leituras": [70, 42, 85],
        "pisos": [50, 50, 50],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Verifique any(l < p for l, p in zip(leituras, pisos)) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "leituras": [70, 42, 85],
        "pisos": [50, 50, 50],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba [l for l, p in zip(leituras, pisos) if l < p] com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 409,
    "titulo": "Alerta de Queda",
    "conceito_logica": "Detectar e listar leituras abaixo do piso usando any() e zip()",
    "boas_vindas_aria": "Fase 409: any(l < p for l, p in zip(leituras, pisos)) identifica quedas pontuais.",
    "missoes": [
        {
            "titulo": "Detectar se alguma leitura caiu abaixo do piso",
            "objetivo": "Use print(any(l < p for l, p in zip(leituras, pisos))) para exibir True ou False.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Combinar any() com zip(leituras, pisos) retorna True se qualquer canal cair abaixo do piso."]},
                {"titulo": "História e contexto", "paragrafos": ["Verifique se há algum valor de leituras menor que seu piso."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [10, 3]\nys = [5, 5]\nprint(any(x < y for x, y in zip(xs, ys)))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba any(l < p for l, p in zip(leituras, pisos)) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Alerta de queda avaliado! Energia atual: {energia}.",
            "dicas": ["Escreva print(any(l < p for l, p in zip(leituras, pisos)))."],
        },
        {
            "titulo": "Listar as leituras que ficaram abaixo do piso",
            "objetivo": "Use print([l for l, p in zip(leituras, pisos) if l < p]) para exibir as quedas.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Filtrar l < p dentro de zip() isola os valores que exigem atenção."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre quais leituras ficaram abaixo do piso."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [10, 3]\nys = [5, 5]\nprint([x for x, y in zip(xs, ys) if x < y])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [l for l, p in zip(leituras, pisos) if l < p] usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Leituras abaixo do piso exibidas! Energia atual: {energia}.",
            "dicas": ["Escreva print([l for l, p in zip(leituras, pisos) if l < p])."],
        },
    ],
}
