# -*- coding: utf-8 -*-
"""Fase 197 — Calcular média apenas dos valores que passam em um filtro."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "valores": [20, 80, 90, 30, 100], "corte": 70}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Filtre [v for v in valores if v >= corte] e exiba a lista com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "valores": [20, 80, 90, 30, 100], "corte": 70}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Calcule a média dos valores >= corte (sum(altos) / len(altos)) e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 197,
    "titulo": "Média Filtrada",
    "conceito_logica": "Calcular média aritmética sobre subconjunto filtrado de valores",
    "boas_vindas_aria": "Fase 197: calcular a média apenas dos valores acima do corte mostra o desempenho real da faixa alta.",
    "missoes": [
        {
            "titulo": "Separar valores de valores que são >= corte (70)",
            "objetivo": "Use altos = [v for v in valores if v >= corte] e exiba altos com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Guardar o subconjunto filtrado em uma variável evita repetir o filtro na hora de somar e contar."]},
                {"titulo": "História e contexto", "paragrafos": ["Separe de valores = [20, 80, 90, 30, 100] os números >= corte = 70."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [10, 50, 70, 20]\nfit = [x for x in xs if x >= 50]\nprint(fit)"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Crie altos com [v for v in valores if v >= corte] e imprima com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Subconjunto filtrado separado! Energia atual: {energia}.",
            "dicas": ["Crie altos = [v for v in valores if v >= corte] e chame print(altos)."],
        },
        {
            "titulo": "Calcular média aritmética dos valores >= corte",
            "objetivo": "Monte altos = [v for v in valores if v >= corte] e exiba print(sum(altos) / len(altos)).",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Dividir sum(altos) por len(altos) calcula a média exata dos itens filtrados."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre a média apenas dos valores em valores que estão com v >= 70."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [10, 50, 70, 20]\nfit = [x for x in xs if x >= 50]\nprint(sum(fit) / len(fit))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Calcule e exiba sum(altos) / len(altos) com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Média filtrada calculada! Energia atual: {energia}.",
            "dicas": ["Após montar altos, chame print(sum(altos) / len(altos))."],
        },
    ],
}
