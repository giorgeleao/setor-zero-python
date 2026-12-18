# -*- coding: utf-8 -*-
"""Fase 433 — Inverter mapeamento de dicionário com dict comprehension."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "portas": {"HTTP": 80, "SSH": 22, "DNS": 53},
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba {v: k for k, v in portas.items()} com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "portas": {"HTTP": 80, "SSH": 22, "DNS": 53},
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sorted(portas.values()) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 433,
    "titulo": "Mapa Reverso",
    "conceito_logica": "Trocar chave e valor com {v: k for k, v in d.items()}",
    "boas_vindas_aria": "Fase 433: inverter portas permite consultar o serviço a partir do número da porta.",
    "missoes": [
        {
            "titulo": "Inverter chaves e valores de portas em novo dicionário",
            "objetivo": "Use print({v: k for k, v in portas.items()}) para exibir o mapa invertido.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Em {v: k for k, v in portas.items()}, o número passa a ser chave e o nome vira valor."]},
                {"titulo": "História e contexto", "paragrafos": ["Inverta portas para consultar serviços por número."]},
                {"titulo": "Exemplo neutro", "exemplo": 'd = {"A": 1, "B": 2}\nprint({v: k for k, v in d.items()})'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba {v: k for k, v in portas.items()} usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Mapa invertido! Energia atual: {energia}.",
            "dicas": ["Escreva print({v: k for k, v in portas.items()})."],
        },
        {
            "titulo": "Listar os números de porta em ordem crescente",
            "objetivo": "Use print(sorted(portas.values())) para exibir as portas ordenadas.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Ordenar .values() facilita varreduras sequenciais de portas."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre os valores de portas em ordem crescente."]},
                {"titulo": "Exemplo neutro", "exemplo": 'd = {"A": 20, "B": 10}\nprint(sorted(d.values()))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sorted(portas.values()) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Portas ordenadas! Energia atual: {energia}.",
            "dicas": ["Escreva print(sorted(portas.values()))."],
        },
    ],
}
