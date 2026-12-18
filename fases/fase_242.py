# -*- coding: utf-8 -*-
"""Fase 242 — Filtrar elementos com condição composta usando and."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "valores": [15, 55, 80, 95, 60],
        "minimo": 50,
        "maximo": 85,
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Filtre [v for v in valores if v >= minimo and v <= maximo] e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "valores": [15, 55, 80, 95, 60],
        "minimo": 50,
        "maximo": 85,
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Some os valores dentro da faixa [v for v in valores if v >= minimo and v <= maximo] com sum(...) e print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 242,
    "titulo": "Faixa Fechada",
    "conceito_logica": "Filtrar valores dentro de um intervalo [minimo, maximo] com operador and",
    "boas_vindas_aria": "Fase 242: combinar v >= minimo and v <= maximo seleciona apenas o que está dentro da faixa.",
    "missoes": [
        {
            "titulo": "Filtrar valores de valores entre minimo (50) e maximo (85)",
            "objetivo": "Use print([v for v in valores if v >= minimo and v <= maximo]) para exibir a lista filtrada.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A condição v >= minimo and v <= maximo exige que ambos os limites sejam respeitados ao mesmo tempo."]},
                {"titulo": "História e contexto", "paragrafos": ["Selecione de valores = [15, 55, 80, 95, 60] os itens entre minimo = 50 e maximo = 85."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [5, 12, 18, 25]\nprint([x for x in xs if x >= 10 and x <= 20])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [v for v in valores if v >= minimo and v <= maximo] usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Valores dentro da faixa filtrados! Energia atual: {energia}.",
            "dicas": ["Escreva print([v for v in valores if v >= minimo and v <= maximo])."],
        },
        {
            "titulo": "Somar valores de valores entre minimo (50) e maximo (85)",
            "objetivo": "Use print(sum(v for v in valores if v >= minimo and v <= maximo)) para exibir a soma.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Passar a expressão filtrada para sum() soma apenas os valores que caem dentro do intervalo."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a soma dos valores que estão entre 50 e 85."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [5, 12, 18, 25]\nprint(sum(x for x in xs if x >= 10 and x <= 20))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(v for v in valores if v >= minimo and v <= maximo) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Soma da faixa calculada! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(v for v in valores if v >= minimo and v <= maximo))."],
        },
    ],
}
