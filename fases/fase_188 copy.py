# -*- coding: utf-8 -*-
"""Fase 188 — Acumular somas por chave em um dicionário."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "lancamentos": [
            ("Norte", 30),
            ("Sul", 50),
            ("Norte", 20),
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Acumule a soma por chave em um dicionário (totais[k] = totais.get(k, 0) + v) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "lancamentos": [
            ("Norte", 30),
            ("Sul", 50),
            ("Norte", 20),
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Acumule por chave em totais e exiba o total de 'Norte' com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 188,
    "titulo": "Acumulador por Chave",
    "conceito_logica": "Somar valores por categoria em dicionário com totais[k] = totais.get(k, 0) + v",
    "boas_vindas_aria": "Fase 188: usar .get(k, 0) + v acumula totais por categoria mesmo na primeira aparição da chave.",
    "missoes": [
        {
            "titulo": "Somar valores de lancamentos por chave em dicionário",
            "objetivo": "Use totais = {} e no for k, v in lancamentos: faça totais[k] = totais.get(k, 0) + v; exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Fazer totais[k] = totais.get(k, 0) + v soma v ao valor atual de k ou inicia em 0 se k ainda não existir."]},
                {"titulo": "História e contexto", "paragrafos": ["Some os valores por região a partir de lancamentos = [(\"Norte\", 30), (\"Sul\", 50), (\"Norte\", 20)]."]},
                {"titulo": "Exemplo neutro", "exemplo": 'movs = [("A", 10), ("B", 5), ("A", 15)]\nsoma_k = {}\nfor k, v in movs:\n    soma_k[k] = soma_k.get(k, 0) + v\nprint(soma_k)'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Acumule os valores por chave em totais e imprima com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Totais acumulados por chave! Energia atual: {energia}.",
            "dicas": ["Use totais[k] = totais.get(k, 0) + v dentro do laço for."],
        },
        {
            "titulo": "Exibir total acumulado da chave 'Norte'",
            "objetivo": "Acumule em totais e exiba print(totais[\"Norte\"]).",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Depois de acumular por chave, consultar totais[\"Norte\"] devolve a soma completa daquela região."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre o valor acumulado para \"Norte\" em lancamentos."]},
                {"titulo": "Exemplo neutro", "exemplo": 'movs = [("A", 10), ("A", 15)]\nsoma_k = {}\nfor k, v in movs:\n    soma_k[k] = soma_k.get(k, 0) + v\nprint(soma_k["A"])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Acumule os totais e imprima totais[\"Norte\"] com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Total de 'Norte' exibido! Energia atual: {energia}.",
            "dicas": ["Após preencher totais, chame print(totais[\"Norte\"])."],
        },
    ],
}
