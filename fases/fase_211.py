# -*- coding: utf-8 -*-
"""Fase 211 — Ordenar registros por chave composta (prioridade e nome)."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "rotas": [
            {"nome": "Rota Sul", "prio": 2, "dist": 50},
            {"nome": "Rota Norte", "prio": 1, "dist": 80},
            {"nome": "Rota Leste", "prio": 1, "dist": 40},
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Ordene rotas por (r['prio'], r['dist']) com sorted() e exiba os 'nome' com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "rotas": [
            {"nome": "Rota Sul", "prio": 2, "dist": 50},
            {"nome": "Rota Norte", "prio": 1, "dist": 80},
            {"nome": "Rota Leste", "prio": 1, "dist": 40},
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba o 'nome' da primeira rota após ordenar por (r['prio'], r['dist']) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 211,
    "titulo": "Chave Composta",
    "conceito_logica": "Desempatar ordenação usando tupla (campo_primario, campo_secundario) em key",
    "boas_vindas_aria": "Fase 211: retornar uma tupla na chave de sorted() resolve empates de prioridade de forma limpa.",
    "missoes": [
        {
            "titulo": "Ordenar rotas por (prio, dist) e exibir os 'nome'",
            "objetivo": "Use ord = sorted(rotas, key=lambda r: (r[\"prio\"], r[\"dist\"])) e exiba [r[\"nome\"] for r in ord] com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Quando key retorna (r[\"prio\"], r[\"dist\"]), o Python ordena primeiro por prio e usa dist para desempatar."]},
                {"titulo": "História e contexto", "paragrafos": ["Ordene rotas por prioridade (\"prio\") e, em caso de empate, pela menor distância (\"dist\")."]},
                {"titulo": "Exemplo neutro", "exemplo": 'itens = [{"id": "B", "p": 1, "d": 20}, {"id": "A", "p": 1, "d": 10}]\nord = sorted(itens, key=lambda x: (x["p"], x["d"]))\nprint([x["id"] for x in ord])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Ordene rotas por (r[\"prio\"], r[\"dist\"]) e imprima os \"nome\" com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Rotas ordenadas por critério composto! Energia atual: {energia}.",
            "dicas": ["Use key=lambda r: (r[\"prio\"], r[\"dist\"]) em sorted() e imprima [r[\"nome\"] for r in ord]."],
        },
        {
            "titulo": "Exibir o 'nome' da primeira rota da ordenação (prio, dist)",
            "objetivo": "Ordene rotas por (r[\"prio\"], r[\"dist\"]) e exiba print(ord[0][\"nome\"]).",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Após ordenar a lista, o índice [0] acessa o primeiro item conforme os critérios definidos."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre o \"nome\" da primeira rota após ordenar por (prio, dist)."]},
                {"titulo": "Exemplo neutro", "exemplo": 'itens = [{"id": "B", "p": 1, "d": 20}, {"id": "A", "p": 1, "d": 10}]\nord = sorted(itens, key=lambda x: (x["p"], x["d"]))\nprint(ord[0]["id"])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Ordene rotas por (r[\"prio\"], r[\"dist\"]) e imprima ord[0][\"nome\"] com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Primeira rota da fila exibida! Energia atual: {energia}.",
            "dicas": ["Após montar ord, chame print(ord[0][\"nome\"])."],
        },
    ],
}
