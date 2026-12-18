# -*- coding: utf-8 -*-
"""Fase 287 — Inverter pares chave:valor de dicionários por meio de função."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "rotas": {"R1": "Norte", "R2": "Sul"},
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina inverter_mapa(d) retornando {v: k for k, v in d.items()}, chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "rotas": {"R1": "Norte", "R2": "Sul"},
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Use inverter_mapa(rotas)['Sul'] e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 287,
    "titulo": "Mapa Invertido",
    "conceito_logica": "Trocar chaves e valores de dicionário com dict comprehension em função",
    "boas_vindas_aria": "Fase 287: inverter_mapa() permite buscar o código a partir do nome da região.",
    "missoes": [
        {
            "titulo": "Criar inverter_mapa(d) e inverter rotas",
            "objetivo": "Defina inverter_mapa(d) retornando {v: k for k, v in d.items()}, chame com rotas e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A compreensão {v: k for k, v in d.items()} cria um novo dicionário usando os valores originais como chaves."]},
                {"titulo": "História e contexto", "paragrafos": ["Inverta rotas = {\"R1\": \"Norte\", \"R2\": \"Sul\"} usando função."]},
                {"titulo": "Exemplo neutro", "exemplo": 'def trocar(m):\n    return {v: k for k, v in m.items()}\n\nprint(trocar({"A": "X"}))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina inverter_mapa(d), chame com rotas e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Mapa invertido por função! Energia atual: {energia}.",
            "dicas": ["Retorne {v: k for k, v in d.items()} e chame print(inverter_mapa(rotas))."],
        },
        {
            "titulo": "Consultar inverter_mapa(rotas)['Sul']",
            "objetivo": "Use print(inverter_mapa(rotas)[\"Sul\"]) para exibir o código associado a 'Sul'.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Consultar [\"Sul\"] no mapa invertido devolve o código correspondente à região."]},
                {"titulo": "História e contexto", "paragrafos": ["Descubra qual código corresponde a \"Sul\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'def trocar(m):\n    return {v: k for k, v in m.items()}\n\nprint(trocar({"A": "X"})["X"])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba inverter_mapa(rotas)[\"Sul\"] usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Código de 'Sul' consultado no mapa invertido! Energia atual: {energia}.",
            "dicas": ["Escreva print(inverter_mapa(rotas)[\"Sul\"])."],
        },
    ],
}
