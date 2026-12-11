# -*- coding: utf-8 -*-
"""Fase 10: Retorno de Dados com return — Capítulo 10 da reconstrução."""
import ast


def _tem_funcao_com_return(arvore):
    for no in ast.walk(arvore):
        if isinstance(no, ast.FunctionDef):
            if any(isinstance(sub, ast.Return) for sub in ast.walk(no)):
                return True
    return False


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_funcao_com_return(arvore):
        return "Crie uma função com 'def' que devolva um valor usando 'return'."
    if not saida.strip():
        return "Chame a função e exiba o valor retornado usando print(...)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_funcao_com_return(arvore):
        return "Use 'return' dentro de uma função 'def' para devolver o resultado calculado."
    if not saida.strip():
        return "Exiba o resultado retornado pela função usando print(...)."
    return None


FASE = {
    "numero": 10,
    "titulo": "Retorno de Dados com return",
    "boas_vindas_aria": (
        "Capítulo 10 — Devolvendo Respostas ao Núcleo: Até aqui, nossas funções "
        "imprimiam na tela. Agora vamos aprender a usar 'return' para uma função "
        "devolver um valor ao programa principal!"
    ),
    "regras_ast": [
        ["def + return", "A função deve conter a palavra-chave return para devolver um valor."],
        ["Uso do retorno", "Chame a função e exiba o resultado com print(...)."],
        ["Criatividade livre", "Escolha os nomes, cálculos e mensagens da sua função."],
    ],
    "missoes": [
        {
            "titulo": "Código de Status da Estação",
            "objetivo": "Crie uma função com 'def' e 'return', chame-a e exiba o retorno com print(...).",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 60,
            "sucesso": (
                "Valor devolvido com precisão! O núcleo recebeu o retorno da função "
                "sem erros. Energia atual: {energia}."
            ),
            "dicas": [
                'Dentro de uma função def, use return "Status ok" (ou outro valor).',
                "Chame a função dentro de print(sua_funcao()) para mostrar o retorno.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: Enviando Resposta ao Núcleo",
                    "paragrafos": [
                        "O núcleo de controle precisa receber uma resposta direta de cada módulo que consulta.",
                        "ARIA explica: 'Enquanto print mostra na tela, return entrega o valor de volta para quem chamou a função.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'def obter_sinal():\n    return "Sinal limpo"\n\nprint(obter_sinal())',
                },
            ],
        },
        {
            "titulo": "Cálculo Retornado pela Função",
            "objetivo": "Crie uma função com 'def' e 'return' que devolva um número e exiba com print(...).",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 70,
            "sucesso": (
                "Marco concluído! Você fechou as 10 primeiras fases com história, "
                "lógica em Python e evolução contínua da cidade. Energia atual: {energia}."
            ),
            "dicas": [
                "Crie uma função que faça uma conta ou retorne um número com return.",
                "Exiba o retorno com print(nome_da_funcao()) para concluir a etapa.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Consolidando a Base do Setor Zero",
                    "paragrafos": [
                        "Com funções que retornam valores, a cidade ganha blocos inteligentes prontos para etapas mais avançadas.",
                        "ARIA celebra: 'Você já domina saída, variáveis, contas, f-strings, decisões, laços, funções e retorno!'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": "def calcular_reserva():\n    return 50 + 25\n\nprint(calcular_reserva())",
                },
            ],
        },
    ],
}