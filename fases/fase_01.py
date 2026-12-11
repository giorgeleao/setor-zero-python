# -*- coding: utf-8 -*-
"""Fase 01: O Despertar do Farol — saídas de texto com print."""
import ast


def _ini_1_1(ctx):
    return {"energia": ctx["energia"]}


def _ver_1_1(arvore, saida, env, ini):
    tem_print = any(
        isinstance(no, ast.Expr)
        and isinstance(no.value, ast.Call)
        and isinstance(no.value.func, ast.Name)
        and no.value.func.id == "print"
        for no in ast.walk(arvore)
    )
    if not tem_print:
        return "Use print(...) para enviar uma mensagem ao console."
    if not saida.strip():
        return "O print foi chamado, mas não exibiu nenhum texto."
    return None


def _eng_1_1(env, ini, saida):
    return ini["energia"] + 20


def _ini_1_2(ctx):
    return {"energia": ctx["energia"]}


def _ver_1_2(arvore, saida, env, ini):
    prints = [
        no for no in ast.walk(arvore)
        if isinstance(no, ast.Expr)
        and isinstance(no.value, ast.Call)
        and isinstance(no.value.func, ast.Name)
        and no.value.func.id == "print"
    ]
    linhas = [ln for ln in saida.splitlines() if ln.strip()]
    if len(prints) < 2 or len(linhas) < 2:
        return "Use dois comandos print() para exibir duas linhas de confirmação."
    return None


def _eng_1_2(env, ini, saida):
    return ini["energia"] + 25


FASE = {
    "numero": 1,
    "titulo": "O Despertar do Farol",
    "boas_vindas_aria": "O Setor Zero mergulhou no escuro após o apagão. O farol central pisca fraco e aguarda os primeiros sinais da sala de controle.",
    "missoes": [
        {
            "titulo": "Primeiro Sinal no Radar",
            "objetivo": "Envie uma mensagem com print() para registrar que o posto de controle voltou a falar.",
            "secoes": [
                {
                    "titulo": "História",
                    "paragrafos": [
                        "Após o apagão que atingiu o Setor Zero, a torre principal ficou silenciosa. A ARIA precisa saber se o canal de comunicação com você está funcionando.",
                        "Cada mensagem que você envia ajuda a reconectar os módulos adormecidos da cidade.",
                    ],
                },
                {
                    "titulo": "O que vamos aprender",
                    "paragrafos": [
                        "Em Python, print (pronuncia-se 'printe', do inglês 'imprimir') serve para mostrar um texto ou valor na tela.",
                        "Palavras e frases que escrevemos ficam entre aspas para o Python entender que aquilo é um texto.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "paragrafos": [
                        "Imagine que você está testando o som de um rádio qualquer:",
                    ],
                    "exemplo": 'print("Alô, teste de som")',
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Use print() com um texto entre aspas para emitir o primeiro sinal do farol.",
                    ],
                },
            ],
            "inicial": _ini_1_1,
            "verificar": _ver_1_1,
            "energia_final": _eng_1_1,
            "sucesso": "O farol respondeu na frequência! Energia: {energia}.",
            "dicas": [
                "Escreva print seguido de parênteses (...).",
                "Coloque o texto entre aspas dentro dos parênteses.",
                "Confira se há aspas abrindo e fechando o texto.",
            ],
        },
        {
            "titulo": "Confirmação Dupla da Linha",
            "objetivo": "Use dois comandos print() (um por linha) para enviar duas mensagens de status.",
            "secoes": [
                {
                    "titulo": "História",
                    "paragrafos": [
                        "Um único pulso chegou até a antena, mas a linha ainda oscila. Enviar duas mensagens em sequência ajuda a estabilizar a comunicação.",
                    ],
                },
                {
                    "titulo": "O que vamos aprender",
                    "paragrafos": [
                        "O Python lê o código de cima para baixo, linha por linha.",
                        "Cada print() em sua própria linha gera uma nova linha na saída.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "paragrafos": [
                        "Veja como uma receita pode mostrar dois passos em linhas separadas:",
                    ],
                    "exemplo": 'print("Passo 1: separar ingredientes")\nprint("Passo 2: aquecer a panela")',
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Escreva dois print() em linhas diferentes para confirmar a estabilidade do sinal.",
                    ],
                },
            ],
            "inicial": _ini_1_2,
            "verificar": _ver_1_2,
            "energia_final": _eng_1_2,
            "sucesso": "Linha dupla estabilizada no Setor Zero! Energia: {energia}.",
            "dicas": [
                "Escreva um print(...) na primeira linha e outro print(...) na linha de baixo.",
                "Cada chamada precisa ter seus próprios parênteses e aspas.",
                "Evite deixar o segundo print fora de ordem ou sem fechar aspas.",
            ],
        },
    ],
}