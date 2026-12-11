# -*- coding: utf-8 -*-
"""Fase 19: Escudo Contra Falhas — tratamento de erros com try e except."""
import ast


def _ini_19_1(ctx):
    return {"energia_base": ctx["energia"], "texto_entrada": "45"}


def _ver_19_1(arvore, saida, env, ini):
    tem_try = any(isinstance(no, ast.Try) for no in ast.walk(arvore))
    if not tem_try:
        return "Use um bloco try / except para proteger a conversão de texto_entrada."
    if not saida.strip():
        return "Exiba uma mensagem com print()."
    return None


def _eng_19_1(env, ini, saida):
    return ini["energia_base"] + 45


def _ini_19_2(ctx):
    return {"energia_base": ctx["energia"], "texto_entrada": "sem-numero"}


def _ver_19_2(arvore, saida, env, ini):
    tem_try = any(isinstance(no, ast.Try) for no in ast.walk(arvore))
    if not tem_try:
        return "Use try e except para tratar quando texto_entrada não é um número válido."
    if not saida.strip():
        return "Exiba uma mensagem amigável com print() dentro do bloco."
    return None


def _eng_19_2(env, ini, saida):
    return ini["energia_base"] + 50


FASE = {
    "numero": 19,
    "titulo": "Escudo Contra Falhas",
    "boas_vindas_aria": "Sensores antigos às vezes mandam textos inesperados no lugar de números. Vamos criar um escudo com try e except.",
    "missoes": [
        {
            "titulo": "Proteger Conversão com try e except",
            "objetivo": "Use try e except tentando converter texto_entrada com int(...) e exiba com print().",
            "secoes": [
                {
                    "titulo": "História",
                    "paragrafos": [
                        "O terminal recebeu texto_entrada = '45'. Converter para número inteiro ajuda nos cálculos, mas exige proteção.",
                    ],
                },
                {
                    "titulo": "O que vamos aprender",
                    "paragrafos": [
                        "int(...) tenta transformar um texto em número inteiro.",
                        "try ('tentar') tenta executar algo arriscado; se der erro, except ('exceto' / 'caso dê erro') assume o controle sem travar o programa.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "paragrafos": [
                        "Tentando ler uma idade digitada como texto:",
                    ],
                    "exemplo": 'entrada = "12"\ntry:\n    numero = int(entrada)\n    print("Idade válida:", numero)\nexcept:\n    print("Digite um número")',
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Escreva um bloco try / except usando int(texto_entrada) e exiba com print().",
                    ],
                },
            ],
            "inicial": _ini_19_1,
            "verificar": _ver_19_1,
            "energia_final": _eng_19_1,
            "sucesso": "Escudo de conversão ativado com sucesso! Energia: {energia}.",
            "dicas": [
                "Escreva try: com dois-pontos e indente int(texto_entrada).",
                "Logo abaixo, alinhado ao try:, escreva except: com dois-pontos.",
                "Indente um print(...) dentro do bloco.",
            ],
        },
        {
            "titulo": "Lidando com Entrada Inválida",
            "objetivo": "Com texto_entrada = 'sem-numero', use try e except para exibir uma mensagem com print().",
            "secoes": [
                {
                    "titulo": "História",
                    "paragrafos": [
                        "Agora chegou texto_entrada = 'sem-numero'. Sem try / except, int(texto_entrada) causaria um erro direto.",
                    ],
                },
                {
                    "titulo": "O que vamos aprender",
                    "paragrafos": [
                        "Quando ocorre um erro dentro do try, o Python pula para o except e executa o plano de segurança.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "paragrafos": [
                        "Tratando quando o texto não pode virar número:",
                    ],
                    "exemplo": 'resposta = "abc"\ntry:\n    valor = int(resposta)\n    print(valor)\nexcept:\n    print("Valor não numérico")',
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Use try e except com int(texto_entrada) e mostre uma mensagem com print().",
                    ],
                },
            ],
            "inicial": _ini_19_2,
            "verificar": _ver_19_2,
            "energia_final": _eng_19_2,
            "sucesso": "Falha absorvida com segurança pela ARIA! Energia: {energia}.",
            "dicas": [
                "Coloque int(texto_entrada) dentro de try:.",
                "Coloque print(...) com mensagem de aviso dentro de except:.",
                "Verifique os dois-pontos e a indentação.",
            ],
        },
    ],
}