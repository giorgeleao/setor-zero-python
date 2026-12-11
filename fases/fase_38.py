# -*- coding: utf-8 -*-
"""Fase 38: Funções com Listas e Dicionários — Capítulo 38 da reconstrução."""
import ast


def _tem_funcao_e_colecao(arvore):
    tem_func = any(isinstance(no, ast.FunctionDef) for no in ast.walk(arvore))
    tem_col = any(isinstance(no, (ast.List, ast.Dict)) for no in ast.walk(arvore))
    return tem_func and tem_col


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_funcao_e_colecao(arvore):
        return "Crie uma função com 'def' e use uma lista [...] ou dicionário {...} para processar dados."
    if not saida.strip():
        return "Chame a função e exiba o resultado no terminal usando print(...)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_funcao_e_colecao(arvore):
        return "Combine função ('def') com lista ou dicionário para gerar o resumo e exiba com print."
    linhas = [linha.strip() for linha in saida.splitlines() if linha.strip()]
    if not linhas:
        return "Exiba o resultado da função no terminal com print(...)."
    return None


FASE = {
    "numero": 38,
    "titulo": "Funções com Listas e Dicionários",
    "boas_vindas_aria": (
        "Capítulo 38 — Organizando Dados em Blocos: Quando funções trabalham "
        "junto com listas e dicionários, o código ganha estrutura de sistema "
        "de verdade!"
    ),
    "regras_ast": [
        ["def + lista/dicionário", "Use função com def e trabalhe com lista [...] ou dicionário {...}."],
        ["Execução visível", "Chame a função e mostre o resultado com print(...)."],
        ["Autoria livre", "Escolha a estrutura e a lógica que fizer mais sentido para você."],
    ],
    "missoes": [
        {
            "titulo": "Função Sobre Lista de Dados",
            "objetivo": "Crie uma lista e uma função com 'def' que trabalhe com ela, chame e exiba com print.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 185,
            "sucesso": (
                "Função integrada à lista! O processamento ficou limpo e fácil "
                "de reutilizar. Energia atual: {energia}."
            ),
            "dicas": [
                'Crie uma lista como cargas = [20, 30, 50] e uma função def resumo_cargas(): que percorra ou meça.',
                "Chame a função e exiba o resultado com print(...).",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: Processando Lotes com Função",
                    "paragrafos": [
                        "Em vez de soltar contas avulsas no meio do script, encapsular a leitura de uma lista em uma função deixa tudo mais claro.",
                        "ARIA explica: 'Funções e coleções formam uma dupla poderosa na organização do código.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'setores_ativos = ["Norte", "Sul"]\ndef listar_ativos():\n    return len(setores_ativos)\n\nprint(f"Total ativo: {listar_ativos()}")',
                },
            ],
        },
        {
            "titulo": "Função Sobre Dicionário de Registro",
            "objetivo": "Crie um dicionário e uma função com 'def' que leia ou atualize dados dele, exibindo com print.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 190,
            "sucesso": (
                "Ficha processada por função! A central ganhou mais clareza na "
                "leitura dos registros. Energia atual: {energia}."
            ),
            "dicas": [
                'Crie um dicionário como usina = {"nome": "Zero", "potencia": 120} e acesse chaves dentro ou fora da função.',
                "Exiba o resultado com print(...) no terminal.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Consultando Fichas Com Limpeza",
                    "paragrafos": [
                        "As fichas da cidade têm vários campos e uma função pode formatar ou consultar o que o painel precisa.",
                        "ARIA diz: 'Separar dados em dicionário e lógica em função facilita muito a manutenção.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'ficha = {"setor": "Zero", "status": "estável"}\ndef exibir_ficha():\n    print(f"Setor {ficha[\'setor\']} -> {ficha[\'status\']}")\n\nexibir_ficha()',
                },
            ],
        },
    ],
}