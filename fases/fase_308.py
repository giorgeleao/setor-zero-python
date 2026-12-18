# -*- coding: utf-8 -*-
"""Fase 308 — Parear chaves e valores com zip() e filtrar por limiar."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "canais": ["C1", "C2", "C3", "C4"],
        "sinal": [40, 88, 52, 94],
        "corte": 80,
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba [c for c, s in zip(canais, sinal) if s >= corte] com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "canais": ["C1", "C2", "C3", "C4"],
        "sinal": [40, 88, 52, 94],
        "corte": 80,
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba [(c, s) for c, s in zip(canais, sinal) if s >= corte] com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 308,
    "titulo": "Canais Fortes",
    "conceito_logica": "Cruzar listas paralelas com zip() para filtrar canais e sinais acima do corte",
    "boas_vindas_aria": "Fase 308: zip(canais, sinal) permite testar o sinal de cada canal sem perder a referência.",
    "missoes": [
        {
            "titulo": "Listar canais com sinal >= corte (80) usando zip()",
            "objetivo": "Use print([c for c, s in zip(canais, sinal) if s >= corte]) para exibir os canais.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Com zip(canais, sinal), o filtro if s >= corte seleciona apenas os canais com sinal forte."]},
                {"titulo": "História e contexto", "paragrafos": ["Identifique quais canais têm sinal >= corte = 80."]},
                {"titulo": "Exemplo neutro", "exemplo": 'ks = ["A", "B"]\nvs = [10, 50]\nprint([k for k, v in zip(ks, vs) if v >= 30])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [c for c, s in zip(canais, sinal) if s >= corte] usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Canais fortes listados! Energia atual: {energia}.",
            "dicas": ["Escreva print([c for c, s in zip(canais, sinal) if s >= corte])."],
        },
        {
            "titulo": "Listar pares (canal, sinal) com sinal >= corte (80)",
            "objetivo": "Use print([(c, s) for c, s in zip(canais, sinal) if s >= corte]) para exibir os pares.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Retornar (c, s) mantém o canal e seu respectivo sinal na saída filtrada."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre os pares (canal, sinal) que atingiram pelo menos 80."]},
                {"titulo": "Exemplo neutro", "exemplo": 'ks = ["A", "B"]\nvs = [10, 50]\nprint([(k, v) for k, v in zip(ks, vs) if v >= 30])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [(c, s) for c, s in zip(canais, sinal) if s >= corte] usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Pares de canais fortes exibidos! Energia atual: {energia}.",
            "dicas": ["Escreva print([(c, s) for c, s in zip(canais, sinal) if s >= corte])."],
        },
    ],
}
