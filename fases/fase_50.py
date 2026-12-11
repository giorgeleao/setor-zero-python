# -*- coding: utf-8 -*-
"""Fase 50: Reconstrução Completa do Setor Zero — Capítulo 50 da reconstrução."""
import ast


def _tem_estrutura_principal(arvore):
    return any(isinstance(no, (ast.For, ast.While, ast.If, ast.FunctionDef)) for no in ast.walk(arvore))


def _tem_dados_ou_variavel(arvore):
    return any(isinstance(no, (ast.List, ast.Dict, ast.Assign)) for no in ast.walk(arvore))


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_estrutura_principal(arvore):
        return "Use 'if', 'for', 'while' ou 'def' para construir sua solução da Fase 50."
    if not saida.strip():
        return "Exiba o resultado da sua solução no terminal usando print(...)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_estrutura_principal(arvore) or not _tem_dados_ou_variavel(arvore):
        return "Combine variáveis/coleções com 'if', 'for', 'while' ou 'def' para o encerramento da Fase 50."
    linhas = [linha.strip() for linha in saida.splitlines() if linha.strip()]
    if len(linhas) < 2:
        return "Exiba pelo menos 2 linhas de encerramento para concluir a Fase 50."
    return None


FASE = {
    "numero": 50,
    "titulo": "Reconstrução Completa do Setor Zero",
    "boas_vindas_aria": (
        "Capítulo 50 — O Setor Zero Ganha Vida: Parabéns por chegar à Fase 50! "
        "Este é o fechamento da primeira leva de 50 fases. Escreva sua própria "
        "solução em Python e celebre a reconstrução do Setor Zero!"
    ),
    "regras_ast": [
        ["Lógica autoral", "Use if, for, while ou def (junto com variáveis, listas ou dicionários)."],
        ["Saída expressiva", "Mostre o resultado no terminal usando print(...)."],
        ["Liberdade criativa total", "Conte a história e resolva o desafio do seu jeito."],
    ],
    "missoes": [
        {
            "titulo": "Assinatura de Lógica do Setor Zero",
            "objetivo": "Crie sua própria solução com 'if', 'for', 'while' ou 'def' e exiba no terminal com print(...).",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 275,
            "sucesso": (
                "Assinatura registrada no Setor Zero! Seu código mostrou "
                "clareza, lógica e identidade própria. Energia atual: {energia}."
            ),
            "dicas": [
                "Escolha uma ideia que você goste (ex.: resumo da cidade, filtro de dados ou função) e implemente.",
                "Exiba a saída no terminal usando print(...).",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: A Luz Volta ao Centro",
                    "paragrafos": [
                        "Da primeira mensagem no terminal até a Fase 50, você transformou comandos simples em lógica estruturada.",
                        "ARIA diz: 'O Setor Zero reflete o que você construiu com paciência e prática.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'def celebrar_setor():\n    pilares = ["Variáveis", "Condições", "Laços", "Funções"]\n    for p in pilares:\n        print(f"Pilar consolidado: {p}")\n\ncelebrar_setor()',
                },
            ],
        },
        {
            "titulo": "Celebração das 50 Fases",
            "objetivo": "Crie sua solução final exibindo pelo menos 2 linhas no terminal para concluir a Fase 50.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 300,
            "sucesso": (
                "Fase 50 e Bloco 10 concluídos! Você completou as 50 primeiras "
                "fases do Setor Zero com lógica, autonomia e criatividade. "
                "Energia atual: {energia}."
            ),
            "dicas": [
                "Combine variáveis/coleções com 'if', 'for', 'while' ou 'def' e imprima pelo menos 2 linhas com print(...).",
                "Escreva sua própria mensagem de encerramento das 50 fases.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Marco Histórico da Fase 50",
                    "paragrafos": [
                        "Cinqüenta fases concluídas marcam uma conquista real na sua jornada de lógica em Python.",
                        "ARIA comemora: 'Você provou que consegue aprender do zero, passo a passo, e criar coisas de verdade!'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'conclusao = {"setor": "Zero", "fases_concluidas": 50}\nprint(f"Setor {conclusao[\'setor\']} reconstruído — {conclusao[\'fases_concluidas\']} fases concluídas")\nprint("Jornada pronta para o próximo capítulo")',
                },
            ],
        },
    ],
}