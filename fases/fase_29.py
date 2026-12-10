# -*- coding: utf-8 -*-
"""Fase 29 - Metas e Desempenho."""
import ast


def _tem_if(arvore):
    return any(isinstance(no, ast.If) for no in ast.walk(arvore))


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_if(arvore):
        return "Usa if e else para avaliar se producao >= meta."
    if saida.strip() != "META ATINGIDA":
        return "Com producao = 140 e meta = 120, a saída deve ser META ATINGIDA."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_if(arvore):
        return "Usa if para atualizar o destaque quando score > melhor_score."
    if env.get("melhor_score") != 160 or env.get("destaque") != "Alfa":
        return "Com score = 160 e melhor_score = 130, destaque deve virar 'Alfa' e melhor_score 160."
    if saida.strip() != "Alfa 160":
        return "Exibe destaque e melhor_score com print(destaque, melhor_score)."
    return None


FASE = {
    "numero": 29,
    "titulo": "Metas da Cidade",
    "boas_vindas_aria": "Vamos verificar se a produção do setor atingiu a meta e atualizar o destaque da rodada.",
    "missoes": [
        {
            "titulo": "Verificação de Meta",
            "objetivo": 'Com producao = 140 e meta = 120: se producao >= meta exibe "META ATINGIDA", senão exibe "ABAIXO DA META".',
            "secoes": [
                {
                    "titulo": "Comparando produção e meta",
                    "paragrafos": [
                        "Se a produção for maior ou igual à meta, o objetivo foi cumprido.",
                    ],
                    "exemplo": 'feito = 80\nalvo = 80\nif feito >= alvo:\n    print("OK")',
                }
            ],
            "inicial": lambda ctx: {"energia": ctx["energia"], "producao": 140, "meta": 120},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini["energia"] + 50,
            "sucesso": "Meta do setor confirmada! Energia atual: {energia}.",
            "dicas": [
                "Escreve if producao >= meta: com dois-pontos.",
                'Dentro do if, exibe "META ATINGIDA"; no else, exibe "ABAIXO DA META".',
                "Confere a escrita exata da mensagem.",
            ],
        },
        {
            "titulo": "Destaque da Rodada",
            "objetivo": 'Com destaque = "Omega", melhor_score = 130, equipe = "Alfa" e score = 160: se score > melhor_score atualiza melhor_score e destaque; exibe destaque, melhor_score.',
            "secoes": [
                {
                    "titulo": "Registrando o destaque",
                    "paragrafos": [
                        "Quando a nova pontuação supera o melhor placar, atualizamos o nome e o valor.",
                    ],
                    "exemplo": 'top = 50\nnome = "A"\nif 70 > top:\n    top = 70\n    nome = "B"\nprint(nome, top)',
                }
            ],
            "inicial": lambda ctx: {
                "energia": ctx["energia"],
                "destaque": "Omega",
                "melhor_score": 130,
                "equipe": "Alfa",
                "score": 160,
            },
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini["energia"] + 50,
            "sucesso": "Destaque da rodada atualizado! Energia atual: {energia}.",
            "dicas": [
                "Escreve if score > melhor_score:.",
                "Dentro do if, faz melhor_score = score e destaque = equipe.",
                "Exibe print(destaque, melhor_score).",
            ],
        },
    ],
}