# -*- coding: utf-8 -*-
"""Fase 487 — Ordenar por tamanho e desempate alfabético com tupla chave."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "nomes": ["sol", "lua", "aurora", "eco"],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sorted(nomes, key=lambda n: (len(n), n)) com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "nomes": ["sol", "lua", "aurora", "eco"],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba [len(n) for n in sorted(nomes, key=lambda n: (len(n), n))] com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 487,
    "titulo": "Ordem Escalonada",
    "conceito_logica": "Usar chave composta (len(n), n) em sorted()",
    "boas_vindas_aria": "Fase 487: ordenar por (len(n), n) agrupa códigos curtos primeiro e desempatados em ordem.",
    "missoes": [
        {
            "titulo": "Ordenar nomes por tamanho e desempate alfabético",
            "objetivo": "Use print(sorted(nomes, key=lambda n: (len(n), n))) para exibir a lista.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Retornar (len(n), n) na chave define critério primário e secundário em sorted()."]},
                {"titulo": "História e contexto", "paragrafos": ["Ordene nomes = [\"sol\", \"lua\", \"aurora\", \"eco\"]."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["b", "aa", "a"]\nprint(sorted(xs, key=lambda s: (len(s), s)))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sorted(nomes, key=lambda n: (len(n), n)) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Lista escalonada! Energia atual: {energia}.",
            "dicas": ["Escreva print(sorted(nomes, key=lambda n: (len(n), n)))."],
        },
        {
            "titulo": "Exibir os comprimentos na ordem resultante",
            "objetivo": "Use print([len(n) for n in sorted(nomes, key=lambda n: (len(n), n))]) para exibir os tamanhos.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Mapear len(n) após a ordenação confirma a progressão de tamanho."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre o tamanho de cada nome após ordenar."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["b", "aa"]\nprint([len(s) for s in sorted(xs, key=lambda s: (len(s), s))])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [len(n) for n in sorted(nomes, key=lambda n: (len(n), n))] usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Comprimentos exibidos! Energia atual: {energia}.",
            "dicas": ["Escreva print([len(n) for n in sorted(nomes, key=lambda n: (len(n), n))])."],
        },
    ],
}
