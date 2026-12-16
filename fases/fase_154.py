# -*- coding: utf-8 -*-
"""Fase 154 — Numerar itens começando em 1 com enumerate(seq, start=1)."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "etapas": ["Inicializar", "Conectar", "Validar"],
    }


def _ver_m1(arvore, saida, env, ini):
    linhas = [ln for ln in saida.splitlines() if ln.strip()]
    if len(linhas) < 3:
        return "Use for num, etapa in enumerate(etapas, start=1): e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "etapas": ["Inicializar", "Conectar", "Validar"],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Monte uma lista de pares (num, etapa) com enumerate(etapas, start=1) e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 154,
    "titulo": "Numeração Base 1",
    "conceito_logica": "Iniciar contagem em 1 com enumerate(iteravel, start=1)",
    "boas_vindas_aria": "Fase 154: start=1 enumera etapas de forma humana (1, 2, 3) sem alterar os índices reais da lista.",
    "missoes": [
        {
            "titulo": "Exibir etapas numeradas a partir de 1",
            "objetivo": "Use for num, etapa in enumerate(etapas, start=1): e imprima num e etapa com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Passar start=1 a enumerate() faz a numeração começar em 1 em vez de 0."]},
                {"titulo": "História e contexto", "paragrafos": ["Exiba a lista de etapas = [\"Inicializar\", \"Conectar\", \"Validar\"] numerada a partir de 1."]},
                {"titulo": "Exemplo neutro", "exemplo": 'acoes = ["Abrir", "Fechar"]\nfor idx, acao in enumerate(acoes, start=1):\n    print(idx, acao)'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Use enumerate(etapas, start=1) e imprima num e etapa com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Etapas numeradas a partir de 1! Energia atual: {energia}.",
            "dicas": ["Use enumerate(etapas, start=1) no laço for e chame print(num, etapa)."],
        },
        {
            "titulo": "Criar lista de tuplas (num, etapa) com start=1",
            "objetivo": "Use print(list(enumerate(etapas, start=1))) para exibir os pares numerados.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Converter enumerate(..., start=1) com list() gera tuplas (numero, item) prontas para uso."]},
                {"titulo": "História e contexto", "paragrafos": ["Gere a lista numerada de etapas começando em 1."]},
                {"titulo": "Exemplo neutro", "exemplo": 'acoes = ["Abrir", "Fechar"]\nprint(list(enumerate(acoes, start=1)))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba list(enumerate(etapas, start=1)) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Lista numerada gerada! Energia atual: {energia}.",
            "dicas": ["Escreva print(list(enumerate(etapas, start=1)))."],
        },
    ],
}
