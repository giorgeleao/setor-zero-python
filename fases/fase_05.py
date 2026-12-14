# -*- coding: utf-8 -*-
"""Fase 05 — Identificar tipos de dados com type()."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "voltagem": 220}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Use print(type(...)) com um valor ou variável para exibir o tipo de dado."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "codigo_setor": "SZ-01"}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Use print(type(...)) para verificar o tipo de um texto ou variável."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 5,
    "titulo": "Leitura de Tipo de Dado",
    "conceito_logica": "Descobrir o tipo de um valor com type()",
    "boas_vindas_aria": "Fase 5: vamos inspecionar o tipo de diferentes dados usando type().",
    "missoes": [
        {
            "titulo": "Verificar tipo numérico",
            "objetivo": "Use print(type(...)) com voltagem (ou um número) para mostrar seu tipo.",
            "secoes": [
                {
                    "titulo": "O que você vai aprender",
                    "paragrafos": [
                        "Você aprende que cada valor tem um tipo em Python, e que type(valor) mostra qual é esse tipo.",
                    ],
                },
                {
                    "titulo": "História e contexto",
                    "paragrafos": [
                        "O sensor lê voltagem = 220 e precisa confirmar o tipo do valor antes de prosseguir.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "exemplo": "contador = 10\nprint(type(contador))",
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Mostre na tela o tipo de voltagem usando print(type(voltagem)).",
                    ],
                },
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Tipo numérico conferido! Energia atual: {energia}.",
            "dicas": [
                "Escreva print(type(voltagem)).",
                "Lembre-se de fechar todos os parênteses.",
            ],
        },
        {
            "titulo": "Verificar tipo de texto",
            "objetivo": "Use print(type(...)) com codigo_setor (ou um texto entre aspas) para ver seu tipo.",
            "secoes": [
                {
                    "titulo": "O que você vai aprender",
                    "paragrafos": [
                        "Textos entre aspas têm um tipo próprio em Python. Com type() você confere isso na prática.",
                    ],
                },
                {
                    "titulo": "História e contexto",
                    "paragrafos": [
                        "A variável codigo_setor guarda \"SZ-01\". Vamos checar o tipo desse identificador.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "exemplo": 'etiqueta = "OK"\nprint(type(etiqueta))',
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Exiba o tipo de codigo_setor usando print(type(codigo_setor)).",
                    ],
                },
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Tipo de texto conferido! Energia atual: {energia}.",
            "dicas": [
                "Use print(type(codigo_setor)).",
                "Confira se há dois parênteses fechando no final.",
            ],
        },
    ],
}