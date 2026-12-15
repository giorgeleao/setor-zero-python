# -*- coding: utf-8 -*-
"""Fase 146 — Capturar o restante dos itens com asterisco (*) no desempacotamento."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "sequencia": [100, 80, 60, 40, 20]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Desempacote primeiro, *resto = sequencia e exiba primeiro e resto com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "sequencia": [100, 80, 60, 40, 20]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Desempacote primeiro, *meio, ultimo = sequencia e exiba primeiro e ultimo com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 146,
    "titulo": "Resto com Asterisco",
    "conceito_logica": "Usar *var no desempacotamento para capturar múltiplos itens restantes",
    "boas_vindas_aria": "Fase 146: o asterisco (*) agrupa os itens intermediários ou finais em uma lista.",
    "missoes": [
        {
            "titulo": "Separar o primeiro item e o restante com *resto",
            "objetivo": "Faça primeiro, *resto = sequencia e exiba primeiro e resto com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Colocar *resto antes da última variável no desempacotamento captura todos os demais elementos em uma lista."]},
                {"titulo": "História e contexto", "paragrafos": ["Separe o primeiro valor de sequencia = [100, 80, 60, 40, 20] do restante."]},
                {"titulo": "Exemplo neutro", "exemplo": "nums = [1, 2, 3, 4]\na, *b = nums\nprint(a, b)"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Faça primeiro, *resto = sequencia e imprima com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Primeiro e resto separados! Energia atual: {energia}.",
            "dicas": ["Escreva primeiro, *resto = sequencia e chame print(primeiro, resto)."],
        },
        {
            "titulo": "Isolar primeiro e último elemento com *meio",
            "objetivo": "Faça primeiro, *meio, ultimo = sequencia e exiba primeiro e ultimo com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Posicionar *meio no centro extrai o primeiro e o último item de forma direta."]},
                {"titulo": "História e contexto", "paragrafos": ["Extraia o primeiro e o último elemento de sequencia."]},
                {"titulo": "Exemplo neutro", "exemplo": "nums = [1, 2, 3, 4]\ninicio, *centro, fim = nums\nprint(inicio, fim)"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Faça primeiro, *meio, ultimo = sequencia e exiba primeiro e ultimo com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Extremos isolados com sucesso! Energia atual: {energia}.",
            "dicas": ["Escreva primeiro, *meio, ultimo = sequencia e chame print(primeiro, ultimo)."],
        },
    ],
}