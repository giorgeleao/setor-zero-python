# -*- coding: utf-8 -*-
"""Fase 14 - Votação e Contagem de Escolhas."""
import ast


def _tem_if(arvore):
    return any(isinstance(no, ast.If) for no in ast.walk(arvore))


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_if(arvore):
        return "Usa if e else para contabilizar o voto em votos_a ou votos_b."
    if env.get("votos_a") != 2 or env.get("votos_b") != 0:
        return "Com voto = 1, votos_a deve subir para 2 e votos_b permanecer em 0."
    if saida.strip() != "2 0":
        return "Exibe votos_a e votos_b com print(votos_a, votos_b)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_if(arvore):
        return "Usa if / elif / else para computar o voto."
    if env.get("votos_a") != 1 or env.get("votos_b") != 2:
        return "Com voto = 2, votos_b deve chegar a 2 e votos_a ficar em 1."
    if saida.strip() != "1 2":
        return "Exibe votos_a e votos_b com print(votos_a, votos_b)."
    return None


FASE = {
    "numero": 14,
    "titulo": "Apuração do Conselho",
    "boas_vindas_aria": "Os moradores do Setor Zero votam em propostas da cidade. Vamos somar os votos com clareza.",
    "missoes": [
        {
            "titulo": "Contabilizando Voto A",
            "objetivo": "Com votos_a = 1, votos_b = 0 e voto = 1: se voto == 1 soma 1 em votos_a, senão soma 1 em votos_b; exibe votos_a, votos_b.",
            "secoes": [
                {
                    "titulo": "Contadores por opção",
                    "paragrafos": [
                        "Cada opção tem seu próprio contador, que aumenta em 1 (+= 1) quando recebe voto.",
                    ],
                    "exemplo": "sim = 0\nnao = 0\nv = 1\nif v == 1:\n    sim += 1\nelse:\n    nao += 1\nprint(sim, nao)",
                }
            ],
            "inicial": lambda ctx: {"energia": ctx["energia"], "votos_a": 1, "votos_b": 0, "voto": 1},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini["energia"] + 40,
            "sucesso": "Voto computado na urna do setor! Energia atual: {energia}.",
            "dicas": [
                "Verifica if voto == 1: e faz votos_a += 1.",
                "No else:, faz votos_b += 1.",
                "Mostra os dois totais com print(votos_a, votos_b).",
            ],
        },
        {
            "titulo": "Contabilizando Voto B",
            "objetivo": "Com votos_a = 1, votos_b = 1 e voto = 2: se voto == 1 soma 1 em votos_a, elif voto == 2 soma 1 em votos_b; exibe votos_a, votos_b.",
            "secoes": [
                {
                    "titulo": "Escolha entre opções",
                    "paragrafos": [
                        "Usar if e elif deixa claro qual código de voto está sendo apurado.",
                    ],
                    "exemplo": "a = 0\nb = 0\nop = 2\nif op == 1:\n    a += 1\nelif op == 2:\n    b += 1\nprint(a, b)",
                }
            ],
            "inicial": lambda ctx: {"energia": ctx["energia"], "votos_a": 1, "votos_b": 1, "voto": 2},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini["energia"] + 40,
            "sucesso": "Apuração da rodada concluída! Energia atual: {energia}.",
            "dicas": [
                "Usa if voto == 1: para votos_a += 1.",
                "Usa elif voto == 2: para votos_b += 1.",
                "Exibe print(votos_a, votos_b) ao final.",
            ],
        },
    ],
}