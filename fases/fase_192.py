# -*- coding: utf-8 -*-
"""Fase 192 — Construir dicionários transformando valores de listas paralelas."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "setores": ["Norte", "Sul"],
        "bases": [50, 70],
        "acrescimo": 10,
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Crie {s: b + acrescimo for s, b in zip(setores, bases)} e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "setores": ["Norte", "Sul"],
        "bases": [50, 70],
        "acrescimo": 10,
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Calcule a soma de todos os valores do dicionário gerado com sum(...) e print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 192,
    "titulo": "Mapa Calculado",
    "conceito_logica": "Gerar dicionário aplicando fórmula aos valores pareados com zip()",
    "boas_vindas_aria": "Fase 192: dict comprehension com zip() monta um mapa já com os valores ajustados.",
    "missoes": [
        {
            "titulo": "Criar dicionário {s: b + acrescimo} com zip(setores, bases)",
            "objetivo": "Use print({s: b + acrescimo for s, b in zip(setores, bases)}) para exibir o mapa.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Dict comprehension com zip() associa cada chave s ao valor calculado b + acrescimo."]},
                {"titulo": "História e contexto", "paragrafos": ["Combine setores = [\"Norte\", \"Sul\"] com bases = [50, 70] somando acrescimo = 10."]},
                {"titulo": "Exemplo neutro", "exemplo": 'ks = ["X", "Y"]\nvs = [10, 20]\nprint({k: v + 5 for k, v in zip(ks, vs)})'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba {s: b + acrescimo for s, b in zip(setores, bases)} com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Mapa calculado criado com sucesso! Energia atual: {energia}.",
            "dicas": ["Escreva print({s: b + acrescimo for s, b in zip(setores, bases)})."],
        },
        {
            "titulo": "Somar valores do mapa {s: b + acrescimo}",
            "objetivo": "Use print(sum(b + acrescimo for _, b in zip(setores, bases))) para exibir o total.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Somar o valor ajustado b + acrescimo para cada par consolida o total sem criar dicionário extra."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a soma de todos os valores após somar acrescimo a bases."]},
                {"titulo": "Exemplo neutro", "exemplo": 'ks = ["X", "Y"]\nvs = [10, 20]\nprint(sum(v + 5 for _, v in zip(ks, vs)))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(b + acrescimo for _, b in zip(setores, bases)) com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Soma do mapa calculado concluída! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(b + acrescimo for _, b in zip(setores, bases)))."],
        },
    ],
}
