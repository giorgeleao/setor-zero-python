# -*- coding: utf-8 -*-
"""Fase 95 — Aplicar filtros combinados em listas de dicionários."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "linhas": [
            {"id": "A1", "kw": 90, "ativa": True},
            {"id": "A2", "kw": 95, "ativa": False},
            {"id": "A3", "kw": 40, "ativa": True},
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Filtre linhas com ativa == True e kw > 50 e exiba os 'id's com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "linhas": [
            {"id": "A1", "kw": 90, "ativa": True},
            {"id": "A2", "kw": 95, "ativa": False},
            {"id": "A3", "kw": 40, "ativa": True},
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Some o 'kw' das linhas com ativa == True e kw > 50 e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 95,
    "titulo": "Filtro Duplo",
    "conceito_logica": "Combinar duas ou mais condições (and) ao filtrar dicionários",
    "boas_vindas_aria": "Fase 95: filtros reais quase sempre combinam estado e faixa numérica.",
    "missoes": [
        {
            "titulo": "Selecionar linhas ativas com kw > 50",
            "objetivo": "Filtre linhas onde x[\"ativa\"] and x[\"kw\"] > 50 e imprima o \"id\" com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Juntar condições com and no filtro seleciona apenas registros que atendem a todos os critérios."]},
                {"titulo": "História e contexto", "paragrafos": ["A lista linhas contém \"A1\", \"A2\" e \"A3\". Queremos as ativas com kw acima de 50."]},
                {"titulo": "Exemplo neutro", "exemplo": 'itens = [{"cod": "X", "v": 20, "ok": True}, {"cod": "Y", "v": 25, "ok": False}]\nfor i in itens:\n    if i["ok"] and i["v"] > 10:\n        print(i["cod"])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Filtre linhas com x[\"ativa\"] and x[\"kw\"] > 50 e exiba o \"id\" com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Filtro duplo aplicado! Energia atual: {energia}.",
            "dicas": ["Use and para exigir ativa verdadeira e kw > 50 ao mesmo tempo."],
        },
        {
            "titulo": "Somar kw das linhas que passaram no filtro duplo",
            "objetivo": "Use sum(x[\"kw\"] for x in linhas if x[\"ativa\"] and x[\"kw\"] > 50) e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Somar com dupla condição no if calcula o total exato dos itens qualificados."]},
                {"titulo": "História e contexto", "paragrafos": ["Some \"kw\" apenas das linhas ativas com kw > 50."]},
                {"titulo": "Exemplo neutro", "exemplo": 'itens = [{"v": 20, "ok": True}, {"v": 5, "ok": True}]\nprint(sum(i["v"] for i in itens if i["ok"] and i["v"] > 10))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Calcule e exiba a soma de \"kw\" das linhas ativas com kw > 50 com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Soma do filtro duplo exibida! Energia atual: {energia}.",
            "dicas": ["Use sum(x[\"kw\"] for x in linhas if x[\"ativa\"] and x[\"kw\"] > 50) dentro de print()."],
        },
    ],
}