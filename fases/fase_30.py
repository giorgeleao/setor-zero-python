# -*- coding: utf-8 -*-
"""Fase 30: Operação Coordenada do Setor Zero — Capítulo 30 da reconstrução."""
import ast


def _tem_estrutura_principal(arvore):
    return any(isinstance(no, (ast.For, ast.While, ast.If, ast.FunctionDef)) for no in ast.walk(arvore))


def _tem_dado_estruturado(arvore):
    return any(isinstance(no, (ast.List, ast.Dict, ast.Assign)) for no in ast.walk(arvore))


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_estrutura_principal(arvore) or not _tem_dado_estruturado(arvore):
        return "Combine variáveis/estruturas de dados com controle de fluxo (if, for, while ou def)."
    if not saida.strip():
        return "Exiba a saída da operação coordenada no terminal usando print(...)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_estrutura_principal(arvore):
        return "Use uma estrutura de controle (if, for, while ou def) para coordenar o encerramento do bloco."
    linhas = [linha.strip() for linha in saida.splitlines() if linha.strip()]
    if len(linhas) < 2:
        return "Exiba pelo menos 2 linhas de resumo no terminal para fechar a Fase 30."
    return None


FASE = {
    "numero": 30,
    "titulo": "Operação Coordenada do Setor Zero",
    "boas_vindas_aria": (
        "Capítulo 30 — Ritmo de Metrópole em Formação: Chegamos à Fase 30! "
        "Vamos coordenar dados, funções, condições e laços para consolidar "
        "mais um grande avanço do Setor Zero."
    ),
    "regras_ast": [
        ["Lógica combinada", "Use variáveis/estruturas de dados junto com if, for, while ou def."],
        ["Relatório claro", "Exiba o andamento ou resumo no terminal com print(...)."],
        ["Autoria livre", "Resolva do seu jeito, com clareza e criatividade."],
    ],
    "missoes": [
        {
            "titulo": "Coordenação de Turno do Setor",
            "objetivo": "Combine dados e controle de fluxo (if, for, while ou def) para operar o turno e exibir.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 150,
            "sucesso": (
                "Turno coordenado com sucesso! Os sistemas da cidade responderam "
                "em harmonia. Energia atual: {energia}."
            ),
            "dicas": [
                'Crie uma lista ou dicionário e use for, if ou def para processar e exibir com print(...).',
                "Escreva mensagens claras mostrando o que o sistema fez.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: O Turno Ganha Autonomia",
                    "paragrafos": [
                        "Com tantos módulos ativos, o turno precisa de uma rotina coordenada que reúna dados e decisão.",
                        "ARIA diz: 'Você já consegue montar pequenos fluxos completos com o seu estilo.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'def rodar_turno():\n    etapas = ["Energia", "Comunicação"]\n    for e in etapas:\n        print(f"Etapa {e} validada")\n\nrodar_turno()',
                },
            ],
        },
        {
            "titulo": "Encerramento do Bloco 6",
            "objetivo": "Monte sua solução de fechamento exibindo pelo menos 2 linhas no terminal com print(...).",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 170,
            "sucesso": (
                "Bloco 6 concluído! Você alcançou a Fase 30 dominando proporções, "
                "dicionários vivos, funções com retorno, testes de cenários e "
                "coordenação de fluxos. Energia atual: {energia}."
            ),
            "dicas": [
                "Use if, for, while ou def e imprima pelo menos 2 linhas contando o avanço do setor.",
                "Sinta-se livre para usar sua própria história e números.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Balanço da Fase 30",
                    "paragrafos": [
                        "Trinta fases concluídas marcam uma nova maturidade na reconstrução do Setor Zero.",
                        "ARIA comemora: 'A cada bloco, seu repertório em Python fica mais sólido e independente.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'setor = 30\nif setor >= 30:\n    print("Marco da Fase 30 alcançado")\n    print("Pronto para o próximo bloco de desafios")',
                },
            ],
        },
    ],
}