# -*- coding: utf-8 -*-
"""Fase 453 — Aplicar piso mínimo em valores de dicionário com dict comprehension."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "reserva": {"R1": 40, "R2": 90, "R3": 20},
        "piso": 50,
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba {k: max(v, piso) for k, v in reserva.items()} com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "reserva": {"R1": 40, "R2": 90, "R3": 20},
        "piso": 50,
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sum(max(v, piso) for v in reserva.values()) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 453,
    "titulo": "Nivelamento de Reserva",
    "conceito_logica": "Elevar valores abaixo do piso com max(v, piso) em dict comprehension",
    "boas_vindas_aria": "Fase 453: {k: max(v, piso) for k, v in reserva.items()} garante reserva mínima por setor.",
    "missoes": [
        {
            "titulo": "Nivelar cada reserva ao piso mínimo (50)",
            "objetivo": "Use print({k: max(v, piso) for k, v in reserva.items()}) para exibir o mapa nivelado.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Usar max(v, piso) mantém valores altos intactos e eleva apenas os abaixo do piso."]},
                {"titulo": "História e contexto", "paragrafos": ["Aplique piso = 50 sobre reserva."]},
                {"titulo": "Exemplo neutro", "exemplo": 'd = {"A": 10, "B": 80}\nprint({k: max(v, 50) for k, v in d.items()})'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba {k: max(v, piso) for k, v in reserva.items()} usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Reservas niveladas! Energia atual: {energia}.",
            "dicas": ["Escreva print({k: max(v, piso) for k, v in reserva.items()})."],
        },
        {
            "titulo": "Somar o total das reservas após o nivelamento",
            "objetivo": "Use print(sum(max(v, piso) for v in reserva.values())) para exibir o total.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Somar max(v, piso) sobre .values() calcula o estoque total nivelado."]},
                {"titulo": "História e contexto", "paragrafos": ["Some os valores de reserva após aplicar piso = 50."]},
                {"titulo": "Exemplo neutro", "exemplo": 'd = {"A": 10, "B": 80}\nprint(sum(max(v, 50) for v in d.values()))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(max(v, piso) for v in reserva.values()) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Total nivelado calculado! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(max(v, piso) for v in reserva.values()))."],
        },
    ],
}
