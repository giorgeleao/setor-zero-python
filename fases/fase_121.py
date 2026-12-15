# -*- coding: utf-8 -*-
"""Fase 121 — Localizar a posição de um item específico em listas."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "estacoes": ["Estacao_A", "Estacao_B", "Estacao_C", "Estacao_D"],
        "alvo": "Estacao_C",
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Use estacoes.index(alvo) (ou similar) e exiba a posição com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "sinais": [10, 20, 10, 40, 10],
        "valor": 10,
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Liste todos os índices onde sinal == valor usando enumerate(sinais) e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 121,
    "titulo": "Rastreador de Posição",
    "conceito_logica": "Encontrar o índice da primeira ocorrência ou de todas as ocorrências em listas",
    "boas_vindas_aria": "Fase 121: localizar em qual posição um sinal aparece ajuda a isolar pontos da rede.",
    "missoes": [
        {
            "titulo": "Achar índice da estação alvo com .index()",
            "objetivo": "Use print(estacoes.index(alvo)) para exibir a posição de alvo em estacoes.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O método lista.index(item) retorna o índice da primeira ocorrência de item na lista."]},
                {"titulo": "História e contexto", "paragrafos": ["Encontre em qual posição de estacoes está \"Estacao_C\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'rotas = ["R1", "R2", "R3"]\nprint(rotas.index("R2"))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba estacoes.index(alvo) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Posição da estação localizada! Energia atual: {energia}.",
            "dicas": ["Escreva print(estacoes.index(alvo))."],
        },
        {
            "titulo": "Listar todos os índices onde valor aparece",
            "objetivo": "Use [i for i, v in enumerate(sinais) if v == valor] e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Enquanto .index() acha só a primeira posição, enumerate() com condição encontra todas as posições."]},
                {"titulo": "História e contexto", "paragrafos": ["A lista sinais repete o valor 10 em várias posições. Descubra todos os índices."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [5, 8, 5]\nprint([idx for idx, val in enumerate(xs) if val == 5])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Liste os índices onde v == valor em sinais e exiba com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Todas as posições mapeadas! Energia atual: {energia}.",
            "dicas": ["Use [i for i, v in enumerate(sinais) if v == valor] dentro de print()."],
        },
    ],
}