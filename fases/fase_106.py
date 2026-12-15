# -*- coding: utf-8 -*-
"""Fase 106 — Inverter chaves e valores de um dicionário para busca reversa."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "codigos": {"Norte": "Z1", "Sul": "Z2", "Leste": "Z3"}}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Inverta o dicionário codigos usando {v: k for k, v in codigos.items()} e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "codigos": {"Norte": "Z1", "Sul": "Z2", "Leste": "Z3"}}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Use o dicionário invertido para consultar o nome correspondente a 'Z2' e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 106,
    "titulo": "Mapa Reverso",
    "conceito_logica": "Inverter chave e valor em dicionários com {v: k for k, v in d.items()}",
    "boas_vindas_aria": "Fase 106: inverter um dicionário permite buscar pelo código e descobrir o nome na hora.",
    "missoes": [
        {
            "titulo": "Criar dicionário invertido de codigos",
            "objetivo": "Use inverso = {v: k for k, v in codigos.items()} e exiba inverso com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Percorrer .items() e montar {v: k for k, v in dic.items()} troca chaves e valores de lugar."]},
                {"titulo": "História e contexto", "paragrafos": ["O dicionário codigos liga nomes de regiões aos códigos \"Z1\", \"Z2\" e \"Z3\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'mapa = {"A": 1, "B": 2}\nrev = {v: k for k, v in mapa.items()}\nprint(rev)'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Inverta codigos com dict comprehension e imprima com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Dicionário invertido criado! Energia atual: {energia}.",
            "dicas": ["Use {v: k for k, v in codigos.items()}."],
        },
        {
            "titulo": "Consultar região pelo código 'Z2'",
            "objetivo": "Com o dicionário invertido, exiba inverso[\"Z2\"] usando print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Com o mapa invertido pronto, a consulta reversa vira um acesso direto por chave."]},
                {"titulo": "História e contexto", "paragrafos": ["Descubra qual região corresponde ao código \"Z2\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'mapa = {"A": 1, "B": 2}\nrev = {v: k for k, v in mapa.items()}\nprint(rev[2])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Inverta codigos e exiba inverso[\"Z2\"] com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Consulta reversa concluída! Energia atual: {energia}.",
            "dicas": ["Acesse inverso[\"Z2\"] dentro de print()."],
        },
    ],
}