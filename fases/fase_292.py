# -*- coding: utf-8 -*-
"""Fase 292 — Converter valores de dicionário para percentual com dict comprehension."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "fracoes": {"Norte": 0.5, "Sul": 0.75, "Leste": 0.25},
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Crie {k: round(v * 100) for k, v in fracoes.items()} e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "fracoes": {"Norte": 0.5, "Sul": 0.75, "Leste": 0.25},
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba max(round(v * 100) for v in fracoes.values()) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 292,
    "titulo": "Escala Percentual",
    "conceito_logica": "Transformar frações em percentuais arredondados com dict comprehension",
    "boas_vindas_aria": "Fase 292: dict comprehension converte frações em percentuais prontos para leitura.",
    "missoes": [
        {
            "titulo": "Converter fracoes para percentuais inteiros em novo dicionário",
            "objetivo": "Use print({k: round(v * 100) for k, v in fracoes.items()}) para exibir o mapa.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Multiplicar v por 100 e aplicar round() dentro de {k: ... for k, v in fracoes.items()} converte o mapa inteiro."]},
                {"titulo": "História e contexto", "paragrafos": ["Converta fracoes = {\"Norte\": 0.5, \"Sul\": 0.75, \"Leste\": 0.25} para percentuais."]},
                {"titulo": "Exemplo neutro", "exemplo": 'd = {"a": 0.2, "b": 0.8}\nprint({k: round(v * 100) for k, v in d.items()})'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba {k: round(v * 100) for k, v in fracoes.items()} usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Mapa percentual criado! Energia atual: {energia}.",
            "dicas": ["Escreva print({k: round(v * 100) for k, v in fracoes.items()})."],
        },
        {
            "titulo": "Exibir o maior percentual arredondado de fracoes",
            "objetivo": "Use print(max(round(v * 100) for v in fracoes.values())) para exibir o pico.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar max() sobre a expressão geradora encontra o maior percentual sem montar dicionário extra."]},
                {"titulo": "História e contexto", "paragrafos": ["Descubra o maior percentual entre as frações."]},
                {"titulo": "Exemplo neutro", "exemplo": 'd = {"a": 0.2, "b": 0.8}\nprint(max(round(v * 100) for v in d.values()))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba max(round(v * 100) for v in fracoes.values()) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Maior percentual exibido! Energia atual: {energia}.",
            "dicas": ["Escreva print(max(round(v * 100) for v in fracoes.values()))."],
        },
    ],
}
