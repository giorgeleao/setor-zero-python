# -*- coding: utf-8 -*-
"""Fase 301 — Separar início e restante de sequências com *resto."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "sequencia": ["INICIO", "P1", "P2", "P3"]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Desempacote cabeca, *resto = sequencia e exiba resto com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "sequencia": ["INICIO", "P1", "P2", "P3"]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Desempacote cabeca, *resto = sequencia e exiba len(resto) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 301,
    "titulo": "Desempacotamento Estendido",
    "conceito_logica": "Capturar o primeiro elemento e o restante de uma lista usando *resto",
    "boas_vindas_aria": "Fase 301: *resto recolhe todos os itens sobrando após o primeiro em uma lista.",
    "missoes": [
        {
            "titulo": "Separar cabeca e *resto em sequencia e exibir resto",
            "objetivo": "Faça cabeca, *resto = sequencia e exiba print(resto).",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Na atribuição cabeca, *resto = sequencia, cabeca recebe o primeiro item e resto vira uma lista com os demais."]},
                {"titulo": "História e contexto", "paragrafos": ["Separe o cabeçalho de sequencia = [\"INICIO\", \"P1\", \"P2\", \"P3\"] dos passos restantes."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["A", "B", "C"]\nh, *tail = xs\nprint(tail)'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Desempacote cabeca, *resto = sequencia e imprima resto com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Restante da sequência extraído! Energia atual: {energia}.",
            "dicas": ["Faça cabeca, *resto = sequencia e chame print(resto)."],
        },
        {
            "titulo": "Contar quantos itens existem em *resto",
            "objetivo": "Faça cabeca, *resto = sequencia e exiba print(len(resto)).",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Após desempacotar com *resto, len(resto) informa quantos passos vêm depois do cabeçalho."]},
                {"titulo": "História e contexto", "paragrafos": ["Informe quantos itens restam após \"INICIO\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["A", "B", "C"]\nh, *tail = xs\nprint(len(tail))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Desempacote cabeca, *resto = sequencia e imprima len(resto) com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Quantidade de itens restantes exibida! Energia atual: {energia}.",
            "dicas": ["Faça cabeca, *resto = sequencia e chame print(len(resto))."],
        },
    ],
}
