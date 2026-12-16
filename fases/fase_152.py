# -*- coding: utf-8 -*-
"""Fase 152 — Inverter mapeamentos de dicionário com dict comprehension."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "portas": {"norte": 8081, "sul": 8082, "leste": 8083},
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Crie um dicionário invertido {v: k for k, v in portas.items()} e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "portas": {"norte": 8081, "sul": 8082, "leste": 8083},
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Inverta portas e consulte a região associada à porta 8082 com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 152,
    "titulo": "Espelho de Chaves",
    "conceito_logica": "Inverter chave e valor de um dicionário usando .items() e dict comprehension",
    "boas_vindas_aria": "Fase 152: inverter um dicionário permite buscar pela porta ou pelo código em segundos.",
    "missoes": [
        {
            "titulo": "Inverter chaves e valores de portas",
            "objetivo": "Use invertido = {v: k for k, v in portas.items()} e exiba invertido com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Com {v: k for k, v in dic.items()}, cada valor vira chave e cada chave vira valor."]},
                {"titulo": "História e contexto", "paragrafos": ["O dicionário portas mapeia região para porta. Inverta para mapear porta para região."]},
                {"titulo": "Exemplo neutro", "exemplo": 'mapa = {"a": 1, "b": 2}\ninv = {v: k for k, v in mapa.items()}\nprint(inv)'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Crie invertido = {v: k for k, v in portas.items()} e imprima com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Dicionário invertido criado! Energia atual: {energia}.",
            "dicas": ["Use {v: k for k, v in portas.items()} e exiba com print()."],
        },
        {
            "titulo": "Consultar região pela porta 8082 no mapa invertido",
            "objetivo": "Crie invertido = {v: k for k, v in portas.items()} e exiba print(invertido[8082]).",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Após inverter o dicionário, a consulta direta invertido[8082] devolve o nome da região."]},
                {"titulo": "História e contexto", "paragrafos": ["Descubra qual região usa a porta 8082."]},
                {"titulo": "Exemplo neutro", "exemplo": 'mapa = {"x": 10, "y": 20}\ninv = {v: k for k, v in mapa.items()}\nprint(inv[20])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Inverta portas e imprima invertido[8082] com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Consulta reversa concluída! Energia atual: {energia}.",
            "dicas": ["Após criar invertido, chame print(invertido[8082])."],
        },
    ],
}
