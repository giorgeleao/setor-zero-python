# -*- coding: utf-8 -*-
"""Fase 334 — Filtrar valores com intervalo duplo na compreensão."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "leituras": [15, 55, 80, 95, 65]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Filtre [x for x in leituras if x >= 50 and x <= 90] e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "leituras": [15, 55, 80, 95, 65]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sum(x for x in leituras if x >= 50 and x <= 90) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 334,
    "titulo": "Filtro Composto",
    "conceito_logica": "Aplicar condição composta (x >= 50 and x <= 90) em compreensão",
    "boas_vindas_aria": "Fase 334: combinar and na cláusula if seleciona apenas leituras dentro da janela esperada.",
    "missoes": [
        {
            "titulo": "Filtrar leituras entre 50 e 90 (inclusive)",
            "objetivo": "Use print([x for x in leituras if x >= 50 and x <= 90]) para exibir os valores.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Usar x >= 50 and x <= 90 na compreensão mantém apenas os valores que atendem aos dois limites."]},
                {"titulo": "História e contexto", "paragrafos": ["Selecione de leituras = [15, 55, 80, 95, 65] os valores entre 50 e 90."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [5, 12, 18, 30]\nprint([x for x in xs if x >= 10 and x <= 20])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [x for x in leituras if x >= 50 and x <= 90] usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Leituras dentro da janela filtradas! Energia atual: {energia}.",
            "dicas": ["Escreva print([x for x in leituras if x >= 50 and x <= 90])."],
        },
        {
            "titulo": "Somar as leituras entre 50 e 90 (inclusive)",
            "objetivo": "Use print(sum(x for x in leituras if x >= 50 and x <= 90)) para exibir a soma.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar sum() sobre o mesmo filtro composto resume o volume dentro da faixa."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a soma das leituras entre 50 e 90."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [5, 12, 18, 30]\nprint(sum(x for x in xs if x >= 10 and x <= 20))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(x for x in leituras if x >= 50 and x <= 90) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Soma das leituras na janela calculada! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(x for x in leituras if x >= 50 and x <= 90))."],
        },
    ],
}
