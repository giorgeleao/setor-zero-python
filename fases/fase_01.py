# -*- coding: utf-8 -*-
"""Fase 01 - Primeiros Sinais (print e textos)."""
import ast


def _tem_print(arvore):
    for no in ast.walk(arvore):
        if isinstance(no, ast.Call) and isinstance(no.func, ast.Name) and no.func.id == "print":
            return True
    return False


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_print(arvore):
        return "Usa o comando print(...) para enviar o sinal ao terminal."
    if saida.strip() != "SETOR ZERO ONLINE":
        return "A saída precisa ser exatamente: SETOR ZERO ONLINE"
    return None


def _verificar_m2(arvore, saida, env, ini):
    linhas = [x.strip() for x in saida.splitlines() if x.strip()]
    if len(linhas) < 2:
        return "Envia duas mensagens separadas usando dois comandos print()."
    if linhas[0] != "ENERGIA ATIVA" or linhas[1] != "SISTEMA PRONTO":
        return "As duas linhas devem ser: ENERGIA ATIVA e depois SISTEMA PRONTO."
    return None


FASE = {
    "numero": 1,
    "titulo": "Primeiros Sinais",
    "boas_vindas_aria": "Bem-vindo ao Setor Zero! Vamos acender as primeiras luzes enviando sinais com print().",
    "missoes": [
        {
            "titulo": "O Primeiro Pulso",
            "objetivo": "Exibe na tela exatamente o texto SETOR ZERO ONLINE usando print().",
            "secoes": [
                {
                    "titulo": "O comando print",
                    "paragrafos": [
                        "Em Python, print (imprimir/exibir) mostra uma mensagem na tela.",
                        "Textos precisam ficar entre aspas duplas ou simples para o computador saber que são palavras e não comandos.",
                    ],
                    "exemplo": 'print("OLA MUNDO")',
                }
            ],
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 20,
            "sucesso": "Sinal recebido! Os Postes de Luz Neon acenderam no Setor Zero. Energia atual: {energia}.",
            "dicas": [
                "Escreve print() com parênteses e coloca o texto entre aspas dentro deles.",
                "Confere as letras maiúsculas: SETOR ZERO ONLINE.",
                'Exemplo de estrutura: print("TEXTO AQUI")',
            ],
        },
        {
            "titulo": "Sequência de Ignição",
            "objetivo": "Exibe ENERGIA ATIVA na primeira linha e SISTEMA PRONTO na segunda linha.",
            "secoes": [
                {
                    "titulo": "Ordem de execução",
                    "paragrafos": [
                        "O computador lê o programa de cima para baixo, uma linha por vez.",
                        "Cada chamada de print() escreve em uma nova linha.",
                    ],
                    "exemplo": 'print("LINHA 1")\nprint("LINHA 2")',
                }
            ],
            "inicial": lambda ctx: {"energia": ctx["energia"]},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini["energia"] + 25,
            "sucesso": "Sequência confirmada! O Gerador Solar entrou em operação. Energia atual: {energia}.",
            "dicas": [
                "Usa dois comandos print(), um embaixo do outro.",
                "Primeira linha: ENERGIA ATIVA. Segunda linha: SISTEMA PRONTO.",
                "Verifica se não faltam aspas ou parênteses em nenhuma das duas linhas.",
            ],
        },
    ],
}