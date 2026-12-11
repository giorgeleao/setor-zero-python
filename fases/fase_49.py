# -*- coding: utf-8 -*-
"""Fase 49: Simulação Integrada de um Módulo — Capítulo 49 da reconstrução."""
import ast


def _tem_logica_e_dados(arvore):
    tem_logica = any(isinstance(no, (ast.For, ast.While, ast.If, ast.FunctionDef)) for no in ast.walk(arvore))
    tem_dados = any(isinstance(no, (ast.List, ast.Dict, ast.Assign)) for no in ast.walk(arvore))
    return tem_logica and tem_dados


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_logica_e_dados(arvore):
        return "Combine dados (variáveis, lista ou dicionário) com lógica ('if', 'for', 'while' ou 'def') para simular o módulo."
    if not saida.strip():
        return "Exiba o funcionamento do módulo no terminal usando print(...)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_logica_e_dados(arvore):
        return "Use dados e lógica combinados para fechar a simulação da Fase 49."
    linhas = [linha.strip() for linha in saida.splitlines() if linha.strip()]
    if len(linhas) < 2:
        return "Exiba pelo menos 2 linhas mostrando o resultado da simulação do módulo."
    return None


FASE = {
    "numero": 49,
    "titulo": "Simulação Integrada de um Módulo",
    "boas_vindas_aria": (
        "Capítulo 49 — Ensaio Geral do Setor: Estamos na penúltima fase da "
        "primeira leva! Vamos simular um módulo inteiro da cidade reunindo "
        "dados, decisões, repetições ou funções do seu jeito."
    ),
    "regras_ast": [
        ["Dados + lógica", "Combine variáveis/coleções com if, for, while ou def."],
        ["Simulação visível", "Mostre o comportamento do módulo no terminal com print(...)."],
        ["Criação livre", "Escolha qual módulo da cidade você quer simular e como ele reage."],
    ],
    "missoes": [
        {
            "titulo": "Simulando o Módulo em Operação",
            "objetivo": "Combine dados e lógica ('if', 'for', 'while' ou 'def') para simular um módulo e exibir.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 245,
            "sucesso": (
                "Módulo simulado com sucesso! O ensaio geral respondeu com "
                "clareza. Energia atual: {energia}."
            ),
            "dicas": [
                "Por exemplo: crie um dicionário ou lista de leituras e use 'for', 'if' ou 'def' para processar.",
                "Exiba a saída do módulo usando print(...).",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: O Módulo Sob Teste",
                    "paragrafos": [
                        "Antes do fechamento oficial do bloco, um módulo crítico passa por um ensaio completo na central.",
                        "ARIA diz: 'Aqui você junta vários conceitos naturais no mesmo código.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'def simular_estacao():\n    leituras = [45, 70, 60]\n    for l in leituras:\n        if l >= 60:\n            print(f"Estação em ritmo forte: {l}")\n\nsimular_estacao()',
                },
            ],
        },
        {
            "titulo": "Prontidão Para a Fase 50",
            "objetivo": "Crie uma solução combinando dados e lógica que exiba pelo menos 2 linhas no terminal.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 255,
            "sucesso": (
                "Ensaio geral aprovado! O Setor Zero está pronto para a Fase 50. "
                "Energia atual: {energia}."
            ),
            "dicas": [
                "Use dados + ('if', 'for', 'while' ou 'def') e exiba pelo menos 2 linhas com print(...).",
                "Conte o que o módulo simulou com as suas próprias palavras.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Último Passo Antes do Marco 50",
                    "paragrafos": [
                        "O ensaio foi bem-sucedido e a central abre caminho para o grande marco da Fase 50.",
                        "ARIA comemora: 'A próxima fase fecha o nosso primeiro bloco de 50!'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'modulo_ok = {"fase": 49, "status": "pronto"}\nprint(f"Módulo da fase {modulo_ok[\'fase\']} verificado")\nprint("Aguardando liberação da Fase 50")',
                },
            ],
        },
    ],
}