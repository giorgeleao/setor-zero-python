# -*- coding: utf-8 -*-
"""Fase 419 — Mapear palavras para seus comprimentos com dict comprehension."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "modulos": ["cpu", "telemetria", "io"]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba {m: len(m) for m in modulos} com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "modulos": ["cpu", "telemetria", "io"]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sum(len(m) for m in modulos) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 419,
    "titulo": "Mapa de Tamanhos",
    "conceito_logica": "Associar cada identificador ao seu len() em dict comprehension",
    "boas_vindas_aria": "Fase 419: {m: len(m) for m in modulos} cria uma tabela rápida de largura por módulo.",
    "missoes": [
        {
            "titulo": "Criar dicionário {m: len(m)} para modulos",
            "objetivo": "Use print({m: len(m) for m in modulos}) para exibir o mapa.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Em dict comprehension, usar len(m) como valor cataloga o tamanho de cada nome."]},
                {"titulo": "História e contexto", "paragrafos": ["Mapeie cada item de modulos para seu comprimento."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["a", "abcd"]\nprint({x: len(x) for x in xs})'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba {m: len(m) for m in modulos} usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Mapa de tamanhos criado! Energia atual: {energia}.",
            "dicas": ["Escreva print({m: len(m) for m in modulos})."],
        },
        {
            "titulo": "Somar o comprimento total de todos os nomes em modulos",
            "objetivo": "Use print(sum(len(m) for m in modulos)) para exibir a soma.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Somar len(m) calcula o espaço total ocupado pelos identificadores."]},
                {"titulo": "História e contexto", "paragrafos": ["Some o tamanho de todos os módulos."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["a", "abcd"]\nprint(sum(len(x) for x in xs))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(len(m) for m in modulos) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Soma de tamanhos calculada! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(len(m) for m in modulos))."],
        },
    ],
}
