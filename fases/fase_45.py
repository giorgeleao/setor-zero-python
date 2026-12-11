# -*- coding: utf-8 -*-
"""Fase 45: Reta Final do Primeiro Setor — Capítulo 45 da reconstrução."""
import ast


def _tem_estrutura_combinada(arvore):
    tem_logica = any(isinstance(no, (ast.For, ast.While, ast.If, ast.FunctionDef)) for no in ast.walk(arvore))
    tem_dados = any(isinstance(no, (ast.List, ast.Dict, ast.Assign)) for no in ast.walk(arvore))
    return tem_logica and tem_dados


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_estrutura_combinada(arvore):
        return "Combine dados (variáveis, lista ou dicionário) com lógica (if, for, while ou def)."
    if not saida.strip():
        return "Exiba o resultado da sua rotina no terminal usando print(...)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_estrutura_combinada(arvore):
        return "Use variáveis/coleções junto com if, for, while ou def para fechar a Fase 45."
    linhas = [linha.strip() for linha in saida.splitlines() if linha.strip()]
    if len(linhas) < 2:
        return "Exiba pelo menos 2 linhas de resumo para concluir o Bloco 9."
    return None


FASE = {
    "numero": 45,
    "titulo": "Reta Final do Primeiro Setor",
    "boas_vindas_aria": (
        "Capítulo 45 — Noventa por Cento da Primeira Leva: Chegamos à Fase 45! "
        "Faltam apenas 5 fases para completar a primeira leva de 50 do Setor Zero. "
        "Mostre sua autonomia escrevendo uma solução clara e criativa!"
    ),
    "regras_ast": [
        ["Dados + lógica", "Combine variáveis/coleções com if, for, while ou def."],
        ["Saída visível", "Mostre o resultado no terminal usando print(...)."],
        ["Liberdade total", "Resolva o problema do seu jeito e conte sua própria história."],
    ],
    "missoes": [
        {
            "titulo": "Rotina Autônoma da Fase 45",
            "objetivo": "Combine dados e controle de fluxo ('if', 'for', 'while' ou 'def') e exiba no terminal.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 225,
            "sucesso": (
                "Rotina executada com autonomia! O Setor Zero entrou na reta final "
                "da primeira leva. Energia atual: {energia}."
            ),
            "dicas": [
                "Crie uma lista, dicionário ou variável e aplique 'if', 'for', 'while' ou 'def' do seu jeito.",
                "Exiba o resultado final usando print(...).",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: Preparando a Reta Final",
                    "paragrafos": [
                        "Com 45 fases no currículo, você já consegue estruturar ideias e traduzi-las para Python com muito mais segurança.",
                        "ARIA diz: 'Escreva do seu jeito e veja o código responder.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'def verificar_lote():\n    lote = [30, 60, 90]\n    for item in lote:\n        if item >= 60:\n            print(f"Lote aprovado: {item}")\n\nverificar_lote()',
                },
            ],
        },
        {
            "titulo": "Encerramento do Bloco 9",
            "objetivo": "Crie sua solução de fechamento exibindo pelo menos 2 linhas no terminal com print(...).",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 250,
            "sucesso": (
                "Bloco 9 concluído! Você alcançou a Fase 45 com empates e "
                "desempates, contagem por categorias, funções reutilizáveis e "
                "simulações de estado. Energia atual: {energia}."
            ),
            "dicas": [
                "Use dados + ('if', 'for', 'while' ou 'def') e imprima pelo menos 2 linhas com print(...).",
                "Celebre a chegada à Fase 45 com a sua própria mensagem.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Quarenta e Cinco Fases Vencidas",
                    "paragrafos": [
                        "A Fase 45 deixa o Setor Zero a um passo do fechamento da primeira leva de 50 fases.",
                        "ARIA comemora: 'Falta só o último bloco para completar 50 fases!'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'marco_45 = {"setor": "Zero", "fase": 45}\nprint(f"Fase {marco_45[\'fase\']} concluída no Setor {marco_45[\'setor\']}")\nprint("Reta final para a Fase 50 iniciada")',
                },
            ],
        },
    ],
}