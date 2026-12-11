# -*- coding: utf-8 -*-
"""Fase 40: Consolidação do Bloco 8 — Capítulo 40 da reconstrução."""
import ast


def _tem_estrutura_logica(arvore):
    return any(isinstance(no, (ast.For, ast.While, ast.If, ast.FunctionDef)) for no in ast.walk(arvore))


def _tem_dados_ou_variavel(arvore):
    return any(isinstance(no, (ast.List, ast.Dict, ast.Assign)) for no in ast.walk(arvore))


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_estrutura_logica(arvore) or not _tem_dados_ou_variavel(arvore):
        return "Combine variáveis/coleções com 'if', 'for', 'while' ou 'def' para montar o sistema da Fase 40."
    if not saida.strip():
        return "Exiba o resultado da sua solução no terminal usando print(...)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_estrutura_logica(arvore):
        return "Use uma estrutura de controle ('if', 'for', 'while' ou 'def') para encerrar o Bloco 8."
    linhas = [linha.strip() for linha in saida.splitlines() if linha.strip()]
    if len(linhas) < 2:
        return "Exiba pelo menos 2 linhas de resumo para concluir a Fase 40."
    return None


FASE = {
    "numero": 40,
    "titulo": "Consolidação do Bloco 8",
    "boas_vindas_aria": (
        "Capítulo 40 — Oitenta por Cento da Primeira Leva: Chegamos à Fase 40! "
        "Reúna suas ideias, crie sua própria lógica em Python e celebre mais "
        "um marco da reconstrução do Setor Zero!"
    ),
    "regras_ast": [
        ["Lógica própria", "Combine dados (variáveis, listas ou dicionários) com if, for, while ou def."],
        ["Saída clara", "Mostre o resultado no terminal usando print(...)."],
        ["Liberdade criativa", "Escreva sua própria solução e narrativa de encerramento do bloco."],
    ],
    "missoes": [
        {
            "titulo": "Mini-Rotina do Setor Zero",
            "objetivo": "Combine dados e lógica ('if', 'for', 'while' ou 'def') para resolver um problema do setor e exibir.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 200,
            "sucesso": (
                "Mini-rotina executada com sucesso! O Setor Zero ganhou mais "
                "autonomia com a sua lógica. Energia atual: {energia}."
            ),
            "dicas": [
                "Escolha um problema simples (ex.: filtrar valores, contar itens ou avaliar um estado) e resolva do seu jeito.",
                "Exiba o resultado no terminal usando print(...).",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: Seu Próprio Código em Ação",
                    "paragrafos": [
                        "Na Fase 40, o foco é você pensar no problema, estruturar a solução e ver seu código rodar com clareza.",
                        "ARIA diz: 'Não existe um único jeito certo de escrever — o importante é a lógica fazer sentido e funcionar.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'leituras_ok = [50, 75, 90]\ntotal_ok = 0\nfor item in leituras_ok:\n    total_ok += item\nprint(f"Total acumulado: {total_ok}")',
                },
            ],
        },
        {
            "titulo": "Marco das 40 Fases",
            "objetivo": "Crie sua solução de fechamento exibindo pelo menos 2 linhas no terminal com print(...).",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 220,
            "sucesso": (
                "Bloco 8 concluído! Você chegou à Fase 40 com estatísticas, casos "
                "limite, funções com coleções, comandos e soluções autorais. "
                "Energia atual: {energia}."
            ),
            "dicas": [
                "Use if, for, while ou def e imprima pelo menos 2 linhas contando o avanço do setor.",
                "Use sua própria imaginação para escrever o fechamento da fase.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Quarenta Fases de Evolução",
                    "paragrafos": [
                        "Quarenta fases mostram consistência e prática contínua em lógica de programação.",
                        "ARIA comemora: 'Você já tem base firme para encarar os próximos desafios e criar projetos fora daqui!'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'def balanco_40():\n    print("Fase 40 concluída no Setor Zero")\n    print("Bloco 8 encerrado com sucesso")\n\nbalanco_40()',
                },
            ],
        },
    ],
}