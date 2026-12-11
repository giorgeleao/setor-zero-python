# -*- coding: utf-8 -*-
"""Fase 35: Resumo de Turno e Expansão da Rede — Capítulo 35 da reconstrução."""
import ast


def _tem_logica_estruturada(arvore):
    return any(isinstance(no, (ast.For, ast.While, ast.If, ast.FunctionDef)) for no in ast.walk(arvore))


def _tem_colecao_ou_variavel(arvore):
    return any(isinstance(no, (ast.List, ast.Dict, ast.Assign)) for no in ast.walk(arvore))


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_logica_estruturada(arvore):
        return "Use 'if', 'for', 'while' ou 'def' para estruturar o resumo do turno."
    if not saida.strip():
        return "Exiba o resumo no terminal usando print(...)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_logica_estruturada(arvore) or not _tem_colecao_ou_variavel(arvore):
        return "Combine variáveis/coleções com 'if', 'for', 'while' ou 'def' para encerrar a Fase 35."
    linhas = [linha.strip() for linha in saida.splitlines() if linha.strip()]
    if len(linhas) < 2:
        return "Exiba pelo menos 2 linhas de resumo para concluir o Bloco 7."
    return None


FASE = {
    "numero": 35,
    "titulo": "Resumo de Turno e Expansão da Rede",
    "boas_vindas_aria": (
        "Capítulo 35 — Setenta por Cento do Primeiro Setor: Chegamos à Fase 35! "
        "Vamos consolidar múltiplas faixas, filtros, acumuladores e funções em "
        "resumos claros da cidade."
    ),
    "regras_ast": [
        ["Lógica em ação", "Use if, for, while ou def com variáveis ou coleções."],
        ["Resumo visível", "Exiba a saída no terminal usando print(...)."],
        ["Estilo autoral", "Monte sua história, seus dados e seus textos do seu jeito."],
    ],
    "missoes": [
        {
            "titulo": "Relatório de Turno da Rede",
            "objetivo": "Estruture uma rotina com 'if', 'for', 'while' ou 'def' e exiba o relatório com print(...).",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 170,
            "sucesso": (
                "Relatório de turno registrado! O Setor Zero avançou com "
                "organização e clareza. Energia atual: {energia}."
            ),
            "dicas": [
                'Crie uma lista ou variável e use for, if ou def para gerar o resumo.',
                "Exiba com print(...) (pode usar f-strings).",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: Consolidando o Turno",
                    "paragrafos": [
                        "Ao fim do turno, a central reúne os sinais da rede para avaliar o avanço do setor.",
                        "ARIA diz: 'Com poucos blocos bem organizados, você consegue montar relatórios claros.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'etapas_ok = ["Energia", "Sensores", "Rotas"]\nfor item in etapas_ok:\n    print(f"Confirmado: {item}")',
                },
            ],
        },
        {
            "titulo": "Encerramento do Bloco 7",
            "objetivo": "Crie uma solução exibindo pelo menos 2 linhas no terminal para fechar a Fase 35.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 190,
            "sucesso": (
                "Bloco 7 concluído! Você chegou à Fase 35 com múltiplas faixas, "
                "filtros em cadastros, acumuladores condicionais e funções com "
                "retorno. Energia atual: {energia}."
            ),
            "dicas": [
                "Use variáveis/coleções junto com if, for, while ou def e gere pelo menos 2 linhas com print(...).",
                "Conte o progresso do Setor Zero com as suas próprias palavras.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Marco da Fase 35",
                    "paragrafos": [
                        "A Fase 35 consolida mais uma etapa firme da reconstrução e aproxima o Setor Zero da fase 40.",
                        "ARIA comemora: 'Cada fase concluída reforça sua confiança para programar além do jogo.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'def balanco_35():\n    marco = 35\n    print(f"Fase {marco} concluída no Setor Zero")\n    print("Rede estável e pronta para o próximo bloco")\n\nbalanco_35()',
                },
            ],
        },
    ],
}