# -*- coding: utf-8 -*-
"""Fase 34: Funções com Lógica Interna e Retorno — Capítulo 34 da reconstrução."""
import ast


def _tem_funcao_com_if_e_return(arvore):
    for no in ast.walk(arvore):
        if isinstance(no, ast.FunctionDef):
            tem_if = any(isinstance(sub, ast.If) for sub in ast.walk(no))
            tem_ret = any(isinstance(sub, ast.Return) for sub in ast.walk(no))
            if tem_if and tem_ret:
                return True
    return False


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_funcao_com_if_e_return(arvore):
        return "Crie uma função com 'def' que tenha 'if' e 'return' dentro dela."
    if not saida.strip():
        return "Chame a função e exiba o retorno no terminal usando print(...)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_funcao_com_if_e_return(arvore):
        return "Crie uma função com 'def', 'if' e 'return' para decidir e devolver uma resposta."
    if not saida.strip():
        return "Exiba o retorno da função no terminal usando print(...)."
    return None


FASE = {
    "numero": 34,
    "titulo": "Funções com Lógica Interna e Retorno",
    "boas_vindas_aria": (
        "Capítulo 34 — Módulos Inteligentes: Quando uma função decide com 'if' "
        "e devolve o resultado com 'return', o resto do programa recebe uma "
        "resposta pronta para usar!"
    ),
    "regras_ast": [
        ["def + if + return", "A função deve tomar decisão com if e devolver valor com return."],
        ["Chamada com print(...)", "Chame a função e exiba o retorno no terminal."],
        ["Regras livres", "Defina a condição e o valor de retorno do seu jeito."],
    ],
    "missoes": [
        {
            "titulo": "Decisor Encapsulado com return",
            "objetivo": "Crie uma função com 'def', 'if' e 'return', chame-a e exiba o retorno com print(...).",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 165,
            "sucesso": (
                "Decisor encapsulado ativo! Sua função avaliou a condição e "
                "devolveu o resultado limpo. Energia atual: {energia}."
            ),
            "dicas": [
                'Escreva def avaliar_setor(): com um if e return "..." dentro.',
                "Fora da função, use print(avaliar_setor()).",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: Centralizando uma Decisão",
                    "paragrafos": [
                        "Em vez de espalhar a mesma regra em vários pontos, uma função avalia e devolve a resposta certa.",
                        "ARIA explica: 'Combinar if e return dentro de def deixa a função clara e reutilizável.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'def checar_meta():\n    atual = 85\n    if atual >= 80:\n        return "Meta atingida"\n    return "Abaixo da meta"\n\nprint(checar_meta())',
                },
            ],
        },
        {
            "titulo": "Calculador Condicional com return",
            "objetivo": "Crie uma função com 'def', 'if' e 'return' que calcule ou escolha um valor e exiba com print.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 170,
            "sucesso": (
                "Calculador condicional pronto! O retorno da função foi exibido "
                "com clareza na central. Energia atual: {energia}."
            ),
            "dicas": [
                "Crie uma função com 'def', 'if' e 'return' (pode retornar número ou texto).",
                "Chame a função dentro de print(...) para mostrar o resultado.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Resposta Direta Para o Painel",
                    "paragrafos": [
                        "O painel de controle precisa de uma função que avalie um cenário e devolva o resultado final.",
                        "ARIA diz: 'Você está escrevendo blocos cada vez mais próximos de código profissional.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": "def bonus_carga():\n    base = 50\n    if base >= 50:\n        return base + 15\n    return base\n\nprint(bonus_carga())",
                },
            ],
        },
    ],
}