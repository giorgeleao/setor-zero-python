# -*- coding: utf-8 -*-
"""Fase 97 — Ordenar por múltiplos critérios usando tuplas em key=lambda."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "itens": [
            {"nome": "B", "prio": 1, "kw": 50},
            {"nome": "A", "prio": 1, "kw": 80},
            {"nome": "C", "prio": 2, "kw": 90},
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Ordene itens usando tupla em key=lambda (ex.: key=lambda x: (x['prio'], -x['kw'])) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "itens": [
            {"nome": "B", "prio": 1, "kw": 50},
            {"nome": "A", "prio": 1, "kw": 80},
            {"nome": "C", "prio": 2, "kw": 90},
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba os nomes ordenados a partir do resultado de sorted() usando print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 97,
    "titulo": "Critério Composto",
    "conceito_logica": "Desempatar ordenações usando tuplas em key=lambda",
    "boas_vindas_aria": "Fase 97: quando dois itens empatam no primeiro critério, uma tupla define o desempate.",
    "missoes": [
        {
            "titulo": "Ordenar por prioridade e desempate por kw",
            "objetivo": "Use sorted(itens, key=lambda x: (x[\"prio\"], -x[\"kw\"])) e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Retornar uma tupla (criterio1, criterio2) em key=lambda ordena pelo primeiro item e usa o segundo para desempatar."]},
                {"titulo": "História e contexto", "paragrafos": ["A lista itens tem prioridade (\"prio\") e potência (\"kw\"). Ordene por prioridade e maior kw."]},
                {"titulo": "Exemplo neutro", "exemplo": 'dados = [{"g": 1, "v": 10}, {"g": 1, "v": 30}]\nprint(sorted(dados, key=lambda d: (d["g"], -d["v"])))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Ordene itens com tupla em key=lambda e imprima com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Ordenação composta concluída! Energia atual: {energia}.",
            "dicas": ["Use parênteses na tupla dentro de key=lambda x: (x[\"prio\"], -x[\"kw\"])."],
        },
        {
            "titulo": "Extrair nomes na ordem resultante",
            "objetivo": "Ordene itens e exiba [x[\"nome\"] for x in ordenados] usando print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Após ordenar uma lista de dicionários, extrair apenas o campo \"nome\" gera a fila final limpa."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre a sequência de nomes após aplicar a ordenação composta."]},
                {"titulo": "Exemplo neutro", "exemplo": 'dados = [{"n": "Z", "g": 2}, {"n": "A", "g": 1}]\nord = sorted(dados, key=lambda d: d["g"])\nprint([d["n"] for d in ord])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Ordene itens e imprima a lista de nomes resultante com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Fila de nomes exibida! Energia atual: {energia}.",
            "dicas": ["Guarde o resultado de sorted() em uma variável e extraia [x[\"nome\"] ...]."],
        },
    ],
}