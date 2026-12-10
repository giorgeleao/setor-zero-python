# -*- coding: utf-8 -*-
"""Fase 10 - Blocos Reutilizáveis (def e return)."""
import ast


def _tem_def(arvore, nome):
    for no in ast.walk(arvore):
        if isinstance(no, ast.FunctionDef) and no.name == nome:
            return True
    return False


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_def(arvore, "ativar_escudo"):
        return "Cria a função usando def ativar_escudo():"
    if saida.strip() != "ESCUDO ATIVO":
        return "Chama ativar_escudo() depois de defini-la para exibir ESCUDO ATIVO."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_def(arvore, "calcular_bonus"):
        return "Cria a função def calcular_bonus():"
    tem_return = any(isinstance(no, ast.Return) for no in ast.walk(arvore))
    if not tem_return:
        return "Usa return dentro da função para devolver o cálculo."
    if env.get("resultado") != 250 or saida.strip() != "250":
        return "Devolve energia + 50 na função, chama calcular_bonus() e exibe resultado."
    return None


FASE = {
    "numero": 10,
    "titulo": "Módulos de Comando",
    "boas_vindas_aria": "Para fechar este primeiro ciclo da metrópole, vamos empacotar comandos em funções com def.",
    "missoes": [
        {
            "titulo": "Primeiro Comando Próprio",
            "objetivo": 'Define a função def ativar_escudo(): que exibe "ESCUDO ATIVO", e depois chama ativar_escudo().',
            "secoes": [
                {
                    "titulo": "Criando funções com def",
                    "paragrafos": [
                        "def (definir) cria um comando próprio com um nome escolhido por ti.",
                        "Definir a função apenas ensina o comando ao Python; para executar, é preciso chamá-la pelo nome com parênteses.",
                    ],
                    "exemplo": 'def saudar():\n    print("OLA SETOR")\n\nsaudar()',
                }
            ],
            "inicial": lambda ctx: {"energia": ctx["energia"]},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini["energia"] + 60,
            "sucesso": "Escudo magnético ativado! Energia atual: {energia}.",
            "dicas": [
                'Escreve def ativar_escudo(): e, com 4 espaços, print("ESCUDO ATIVO").',
                "Depois, fora da função (sem espaços à esquerda), escreve ativar_escudo().",
                "Não esqueças os parênteses tanto no def quanto na chamada.",
            ],
        },
        {
            "titulo": "Retorno de Energia",
            "objetivo": "Com energia = 200, cria def calcular_bonus(): que faz return energia + 50, chama calcular_bonus() e exibe resultado.",
            "secoes": [
                {
                    "titulo": "Devolvendo valores com return",
                    "paragrafos": [
                        "return (retornar/devolver) envia um resultado de volta para quem chamou a função.",
                        "Neste simulador, ao chamar uma função com return, o valor devolvido fica guardado na variável resultado.",
                    ],
                    "exemplo": "base = 100\ndef dobrar():\n    return base * 2\n\ndobrar()\nprint(resultado)",
                }
            ],
            "inicial": lambda ctx: {"energia": 200},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: 250,
            "sucesso": "Primeiro ciclo de 10 fases concluído! A Metrópole Zero brilha no horizonte. Energia atual: {energia}.",
            "dicas": [
                "Dentro de def calcular_bonus(): escreve return energia + 50.",
                "Fora da função, chama calcular_bonus().",
                "Na linha seguinte, exibe o valor guardado com print(resultado).",
            ],
        },
    ],
}