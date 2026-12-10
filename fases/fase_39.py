# -*- coding: utf-8 -*-
"""Fase 39 - Metas e Bônus de Operação."""
import ast


def _tem_if(arvore):
    return any(isinstance(no, ast.If) for no in ast.walk(arvore))


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_if(arvore):
        return "Usa if para adicionar bônus quando producao >= meta."
    if env.get("pontos") != 150:
        return "Com pontos = 120, producao = 100, meta = 100 e bonus = 30, pontos deve chegar a 150."
    if saida.strip() != "150":
        return "Exibe pontos com print(pontos)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_if(arvore):
        return "Usa if para atualizar melhor_marca e destaque quando marca > melhor_marca."
    if env.get("melhor_marca") != 175 or env.get("destaque") != "Norte":
        return "Com marca = 175 e melhor_marca = 150, destaque deve virar 'Norte' e melhor_marca 175."
    if saida.strip() != "Norte 175":
        return "Exibe destaque e melhor_marca com print(destaque, melhor_score/melhor_marca)."
    return None


FASE = {
    "numero": 39,
    "titulo": "Bônus e Destaque",
    "boas_vindas_aria": "Quando a equipe cumpre a meta, a cidade libera bônus e destaca a melhor marca.",
    "missoes": [
        {
            "titulo": "Bônus por Meta",
            "objetivo": "Com pontos = 120, producao = 100, meta = 100 e bonus = 30: se producao >= meta, soma bonus em pontos; exibe print(pontos).",
            "secoes": [
                {
                    "titulo": "Aplicando bônus condicional",
                    "paragrafos": [
                        "Se a produção atingir ou superar a meta, somamos bonus ao total de pontos.",
                    ],
                    "exemplo": "pts = 50\nif feito >= alvo:\n    pts += 20\nprint(pts)",
                }
            ],
            "inicial": lambda ctx: {
                "energia": ctx["energia"],
                "pontos": 120,
                "producao": 100,
                "meta": 100,
                "bonus": 30,
            },
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini["energia"] + 50,
            "sucesso": "Bônus creditado na operação! Energia atual: {energia}.",
            "dicas": [
                "Escreve if producao >= meta: com dois-pontos.",
                "Dentro do if, faz pontos += bonus.",
                "Fora do if, exibe print(pontos).",
            ],
        },
        {
            "titulo": "Maior Marca da Rodada",
            "objetivo": 'Com destaque = "Sul", melhor_marca = 150, setor = "Norte" e marca = 175: se marca > melhor_marca atualiza melhor_marca e destaque; exibe print(destaque, melhor_marca).',
            "secoes": [
                {
                    "titulo": "Registrando o novo destaque",
                    "paragrafos": [
                        "Atualiza melhor_marca e destaque juntos quando marca for maior.",
                    ],
                    "exemplo": 'top = 80\nnome = "A"\nif 95 > top:\n    top = 95\n    nome = "B"\nprint(nome, top)',
                }
            ],
            "inicial": lambda ctx: {
                "energia": ctx["energia"],
                "destaque": "Sul",
                "melhor_marca": 150,
                "setor": "Norte",
                "marca": 175,
            },
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini["energia"] + 50,
            "sucesso": "Destaque da rodada atualizado! Energia atual: {energia}.",
            "dicas": [
                "Escreve if marca > melhor_marca: com dois-pontos.",
                "Dentro do if, faz melhor_marca = marca e destaque = setor.",
                "Exibe print(destaque, melhor_marca).",
            ],
        },
    ],
}