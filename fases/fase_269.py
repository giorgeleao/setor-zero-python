# -*- coding: utf-8 -*-
"""Fase 269 — Calcular diferenças pareadas com zip() e dict comprehension."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "rotas": ["R1", "R2", "R3"],
        "meta": [50, 80, 60],
        "real": [60, 75, 65],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Crie {r: re - me for r, me, re in zip(rotas, meta, real)} e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "rotas": ["R1", "R2", "R3"],
        "meta": [50, 80, 60],
        "real": [60, 75, 65],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Conte quantas rotas superaram a meta (re >= me) com sum(1 for _, me, re in zip(rotas, meta, real) if re >= me) e print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 269,
    "titulo": "Saldo por Rota",
    "conceito_logica": "Comparar meta e realizado por chave usando zip() em dicionário e contagem",
    "boas_vindas_aria": "Fase 269: zip(rotas, meta, real) cruza o planejado e o executado rota a rota.",
    "missoes": [
        {
            "titulo": "Montar mapa de saldo {r: re - me} com zip(rotas, meta, real)",
            "objetivo": "Use print({r: re - me for r, me, re in zip(rotas, meta, real)}) para exibir os saldos.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A dict comprehension com zip(rotas, meta, real) associa cada rota ao seu saldo (realizado menos meta)."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule o saldo re - me para cada rota em rotas."]},
                {"titulo": "Exemplo neutro", "exemplo": 'ks = ["A", "B"]\nm = [10, 20]\nr = [12, 18]\nprint({k: v2 - v1 for k, v1, v2 in zip(ks, m, r)})'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba {r: re - me for r, me, re in zip(rotas, meta, real)} usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Mapa de saldos montado! Energia atual: {energia}.",
            "dicas": ["Escreva print({r: re - me for r, me, re in zip(rotas, meta, real)})."],
        },
        {
            "titulo": "Contar quantas rotas atingiram ou superaram a meta (re >= me)",
            "objetivo": "Use print(sum(1 for _, me, re in zip(rotas, meta, real) if re >= me)) para exibir a contagem.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Testar re >= me dentro de sum(1 for ...) conta quantas rotas bateram a meta."]},
                {"titulo": "História e contexto", "paragrafos": ["Conte quantas rotas tiveram re >= me."]},
                {"titulo": "Exemplo neutro", "exemplo": 'ks = ["A", "B"]\nm = [10, 20]\nr = [12, 18]\nprint(sum(1 for _, v1, v2 in zip(ks, m, r) if v2 >= v1))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(1 for _, me, re in zip(rotas, meta, real) if re >= me) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Contagem de metas atingidas concluída! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(1 for _, me, re in zip(rotas, meta, real) if re >= me))."],
        },
    ],
}
