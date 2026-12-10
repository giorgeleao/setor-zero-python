# -*- coding: utf-8 -*-
"""Fase 15 - Contagem de Grupos e Perfis."""
import ast


def _tem_if(arvore):
    return any(isinstance(no, ast.If) for no in ast.walk(arvore))


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_if(arvore):
        return "Usa if e else para contar perfis 'A' e 'B'."
    if env.get("qtd_a") != 1 or env.get("qtd_b") != 1:
        return "Com perfil = 'A', qtd_a deve ser 1 e qtd_b deve continuar 1."
    if saida.strip() != "1 1":
        return "Exibe qtd_a e qtd_b com print(qtd_a, qtd_b)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_if(arvore):
        return "Usa if / elif para classificar o código do módulo."
    if env.get("ativos") != 3 or env.get("reserva") != 1:
        return "Com status = 1, ativos deve ir para 3 e reserva permanecer 1."
    if saida.strip() != "3 1":
        return "Exibe ativos e reserva com print(ativos, reserva)."
    return None


FASE = {
    "numero": 15,
    "titulo": "Classificação de Equipes",
    "boas_vindas_aria": "Separar registros por categoria ajuda a planejar equipes e reservas no Setor Zero.",
    "missoes": [
        {
            "titulo": "Contagem por Perfil",
            "objetivo": 'Com qtd_a = 0, qtd_b = 1 e perfil = "A": se perfil == "A" soma 1 em qtd_a, senão soma 1 em qtd_b; exibe qtd_a, qtd_b.',
            "secoes": [
                {
                    "titulo": "Comparando textos",
                    "paragrafos": [
                        'Lembra que textos como "A" precisam ficar entre aspas ao comparar com ==.',
                    ],
                    "exemplo": 'tipo = "X"\nif tipo == "X":\n    print("IGUAL")',
                }
            ],
            "inicial": lambda ctx: {"energia": ctx["energia"], "qtd_a": 0, "qtd_b": 1, "perfil": "A"},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini["energia"] + 40,
            "sucesso": "Perfis contabilizados! Energia atual: {energia}.",
            "dicas": [
                'Compara perfil == "A" dentro do if.',
                "Soma 1 em qtd_a quando for verdadeiro, e em qtd_b no else.",
                "Exibe print(qtd_a, qtd_b).",
            ],
        },
        {
            "titulo": "Ativos e Reserva",
            "objetivo": "Com ativos = 2, reserva = 1 e status = 1: se status == 1 soma 1 em ativos, elif status == 0 soma 1 em reserva; exibe ativos, reserva.",
            "secoes": [
                {
                    "titulo": "Contadores independentes",
                    "paragrafos": [
                        "Cada condição atualiza apenas o contador correspondente ao caso.",
                    ],
                    "exemplo": "ok = 0\nerr = 0\nest = 1\nif est == 1:\n    ok += 1\nelif est == 0:\n    err += 1\nprint(ok, err)",
                }
            ],
            "inicial": lambda ctx: {"energia": ctx["energia"], "ativos": 2, "reserva": 1, "status": 1},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini["energia"] + 40,
            "sucesso": "Quadro de equipes atualizado! Energia atual: {energia}.",
            "dicas": [
                "Escreve if status == 1: com ativos += 1.",
                "Usa elif status == 0: com reserva += 1.",
                "Exibe print(ativos, reserva) ao final.",
            ],
        },
    ],
}