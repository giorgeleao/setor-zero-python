# -*- coding: utf-8 -*-
"""Fase 28: Funções que Processam e Retornam Resultados — Capítulo 28 da reconstrução."""
import ast


def _tem_funcao_com_calculo_ou_retorno(arvore):
    for no in ast.walk(arvore):
        if isinstance(no, ast.FunctionDef):
            tem_return = any(isinstance(sub, ast.Return) for sub in ast.walk(no))
            if tem_return:
                return True
    return False


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_funcao_com_calculo_ou_retorno(arvore):
        return "Crie uma função com 'def' que utilize 'return' para devolver um resultado."
    if not saida.strip():
        return "Chame a função e exiba o retorno no terminal usando print(...)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_funcao_com_calculo_ou_retorno(arvore):
        return "Crie uma função com 'def' e 'return' para processar dados e devolver uma resposta."
    if not saida.strip():
        return "Exiba o retorno da função com print(...) para concluir a missão."
    return None


FASE = {
    "numero": 28,
    "titulo": "Funções que Processam e Retornam Resultados",
    "boas_vindas_aria": (
        "Capítulo 28 — Fábrica de Respostas: Funções que retornam valores "
        "permitem que o código principal receba respostas prontas, formate "
        "mensagens ou decida o próximo passo!"
    ),
    "regras_ast": [
        ["Função com return", "Defina uma função com 'def' e devolva um valor com 'return'."],
        ["Chamada e exibição", "Chame a função e mostre o retorno usando print(...)."],
        ["Lógica livre", "Crie os cálculos, textos e nomes de função do seu jeito."],
    ],
    "missoes": [
        {
            "titulo": "Função que Calcula e Retorna",
            "objetivo": "Crie uma função com 'def' que calcule algo e devolva com 'return', depois exiba com print.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 140,
            "sucesso": (
                "Cálculo encapsulado com sucesso! A função devolveu o valor "
                "pronto para ser exibido. Energia atual: {energia}."
            ),
            "dicas": [
                "Escreva def somar_setor(): com variáveis internas, uma conta e return resultado.",
                "Fora da função, use print(somar_setor()).",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: Delegando o Cálculo à Função",
                    "paragrafos": [
                        "O painel de energia precisa de um bloco que calcule um valor e devolva o resultado ao programa principal.",
                        "ARIA explica: 'Quando uma função usa return, ela entrega um valor de volta para quem a chamou.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": "def calcular_bloco():\n    a = 25\n    b = 15\n    return a + b\n\nprint(calcular_bloco())",
                },
            ],
        },
        {
            "titulo": "Função que Gera Diagnóstico",
            "objetivo": "Crie uma função com 'def' e 'return' que devolva um diagnóstico e exiba com print(...).",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 145,
            "sucesso": (
                "Diagnóstico retornado! Sua função produziu uma resposta clara "
                "para o Setor Zero. Energia atual: {energia}."
            ),
            "dicas": [
                'Crie uma função com def que retorne um texto ou número usando return.',
                "Chame a função dentro de print(...) para exibir o resultado.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Respostas Prontas Para a Central",
                    "paragrafos": [
                        "A central quer consultar uma função de diagnóstico e receber um retorno direto sobre o estado do sistema.",
                        "ARIA diz: 'Retornar valores deixa suas funções muito mais versáteis.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'def status_link():\n    return "Link estável para transmissão"\n\nprint(status_link())',
                },
            ],
        },
    ],
}