# -*- coding: utf-8 -*-
"""Fase 311 — Unir conjuntos sem duplicatas com | e sorted()."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "rota_a": {"R1", "R2"},
        "rota_b": {"R2", "R3"},
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sorted(rota_a | rota_b) com print() para listar a união ordenada."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "rota_a": {"R1", "R2"},
        "rota_b": {"R2", "R3"},
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba len(rota_a | rota_b) com print() para mostrar o total único."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 311,
    "titulo": "União de Rotas",
    "conceito_logica": "Combinar dois conjuntos sem repetição usando | e medir tamanho",
    "boas_vindas_aria": "Fase 311: rota_a | rota_b reúne todas as rotas únicas dos dois conjuntos.",
    "missoes": [
        {
            "titulo": "Listar união de rota_a e rota_b em ordem com sorted()",
            "objetivo": "Use print(sorted(rota_a | rota_b)) para exibir as rotas unidas.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O operador | em conjuntos une os elementos sem duplicatas; sorted() organiza a saída."]},
                {"titulo": "História e contexto", "paragrafos": ["Una rota_a = {\"R1\", \"R2\"} e rota_b = {\"R2\", \"R3\"}."]},
                {"titulo": "Exemplo neutro", "exemplo": 'a = {"X", "Y"}\nb = {"Y", "Z"}\nprint(sorted(a | b))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sorted(rota_a | rota_b) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "União de rotas listada! Energia atual: {energia}.",
            "dicas": ["Escreva print(sorted(rota_a | rota_b))."],
        },
        {
            "titulo": "Contar o total de rotas únicas com len(rota_a | rota_b)",
            "objetivo": "Use print(len(rota_a | rota_b)) para exibir a contagem.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar len() sobre rota_a | rota_b informa quantas rotas distintas existem no total."]},
                {"titulo": "História e contexto", "paragrafos": ["Informe quantas rotas únicas existem após a união."]},
                {"titulo": "Exemplo neutro", "exemplo": 'a = {"X", "Y"}\nb = {"Y", "Z"}\nprint(len(a | b))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba len(rota_a | rota_b) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Total de rotas únicas exibido! Energia atual: {energia}.",
            "dicas": ["Escreva print(len(rota_a | rota_b))."],
        },
    ],
}
