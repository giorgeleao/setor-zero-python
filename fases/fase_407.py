# -*- coding: utf-8 -*-
"""Fase 407 — Ordenar por valor decrescente usando sinal negativo na chave."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "rotas": [
            {"cod": "R1", "pts": 80},
            {"cod": "R2", "pts": 80},
            {"cod": "R3", "pts": 95},
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Ordene com key=lambda r: (-r['pts'], r['cod']) e exiba [r['cod'] for r in ord] com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "rotas": [
            {"cod": "R1", "pts": 80},
            {"cod": "R2", "pts": 80},
            {"cod": "R3", "pts": 95},
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sorted(rotas, key=lambda r: (-r['pts'], r['cod']))[0]['pts'] com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 407,
    "titulo": "Desempate Misto",
    "conceito_logica": "Combinar (-pts, cod) em sorted() para decrescente com desempate crescente",
    "boas_vindas_aria": "Fase 407: (-r['pts'], r['cod']) põe o maior score primeiro e desempata em ordem alfabética.",
    "missoes": [
        {
            "titulo": "Ordenar rotas por (-pts, cod) e listar códigos",
            "objetivo": "Use ord = sorted(rotas, key=lambda r: (-r[\"pts\"], r[\"cod\"])) e exiba print([r[\"cod\"] for r in ord]).",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Negar um número na chave (-r[\"pts\"]) inverte apenas esse critério, mantendo r[\"cod\"] crescente."]},
                {"titulo": "História e contexto", "paragrafos": ["Ordene rotas por maior pontuação e, em empate, menor código."]},
                {"titulo": "Exemplo neutro", "exemplo": 'ls = [{"c": "B", "p": 10}, {"c": "A", "p": 10}]\nord = sorted(ls, key=lambda x: (-x["p"], x["c"]))\nprint([x["c"] for x in ord])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Ordene por (-r[\"pts\"], r[\"cod\"]) e imprima os códigos com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Desempate misto aplicado! Energia atual: {energia}.",
            "dicas": ["Use ord = sorted(rotas, key=lambda r: (-r[\"pts\"], r[\"cod\"])) e chame print([r[\"cod\"] for r in ord])."],
        },
        {
            "titulo": "Exibir a pontuação do primeiro colocado",
            "objetivo": "Use print(sorted(rotas, key=lambda r: (-r[\"pts\"], r[\"cod\"]))[0][\"pts\"]) para exibir o score.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Indexar [0] na lista ordenada acessa o líder do ranking."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre o valor de 'pts' da primeira rota."]},
                {"titulo": "Exemplo neutro", "exemplo": 'ls = [{"c": "B", "p": 10}, {"c": "A", "p": 20}]\nprint(sorted(ls, key=lambda x: (-x["p"], x["c"]))[0]["p"])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba a pontuação do primeiro colocado usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Pontuação líder exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(sorted(rotas, key=lambda r: (-r[\"pts\"], r[\"cod\"]))[0][\"pts\"])."],
        },
    ],
}
