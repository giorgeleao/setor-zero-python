# -*- coding: utf-8 -*-
"""Fase 357 — Somar valores numéricos extraídos de registros com condição."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "itens": [
            {"nome": "A", "val": 25, "ativo": True},
            {"nome": "B", "val": 60, "ativo": False},
            {"nome": "C", "val": 45, "ativo": True},
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Some sum(i['val'] for i in itens if i['ativo']) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "itens": [
            {"nome": "A", "val": 25, "ativo": True},
            {"nome": "B", "val": 60, "ativo": False},
            {"nome": "C", "val": 45, "ativo": True},
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba [i['nome'] for i in itens if i['ativo']] com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 357,
    "titulo": "Soma Ativa",
    "conceito_logica": "Somar valores e listar nomes apenas de itens ativos",
    "boas_vindas_aria": "Fase 357: filtrar por ativo ignora itens desligados no fechamento do lote.",
    "missoes": [
        {
            "titulo": "Somar 'val' dos itens com ativo == True",
            "objetivo": "Use print(sum(i[\"val\"] for i in itens if i[\"ativo\"])) para exibir o total.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A expressão sum(i[\"val\"] for i in itens if i[\"ativo\"]) acumula apenas valores ativos."]},
                {"titulo": "História e contexto", "paragrafos": ["Some \"val\" dos itens ativos em itens."]},
                {"titulo": "Exemplo neutro", "exemplo": 'ls = [{"v": 10, "ok": True}, {"v": 30, "ok": False}]\nprint(sum(x["v"] for x in ls if x["ok"]))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(i[\"val\"] for i in itens if i[\"ativo\"]) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Soma dos itens ativos concluída! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(i[\"val\"] for i in itens if i[\"ativo\"]))."],
        },
        {
            "titulo": "Listar 'nome' dos itens com ativo == True",
            "objetivo": "Use print([i[\"nome\"] for i in itens if i[\"ativo\"]]) para exibir os nomes.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Projetar i[\"nome\"] dentro do mesmo filtro mostra quais itens entraram na soma."]},
                {"titulo": "História e contexto", "paragrafos": ["Liste os nomes dos itens ativos."]},
                {"titulo": "Exemplo neutro", "exemplo": 'ls = [{"n": "X", "ok": True}, {"n": "Y", "ok": False}]\nprint([x["n"] for x in ls if x["ok"]])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [i[\"nome\"] for i in itens if i[\"ativo\"]] usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Nomes dos itens ativos exibidos! Energia atual: {energia}.",
            "dicas": ["Escreva print([i[\"nome\"] for i in itens if i[\"ativo\"]])."],
        },
    ],
}
