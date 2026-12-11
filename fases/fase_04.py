# -*- coding: utf-8 -*-
"""Fase 04: O Guardião da Subestação — decisões com if e else."""
import ast


def _ini_4_1(ctx):
    return {"energia_base": ctx["energia"], "tensao": 120}


def _ver_4_1(arvore, saida, env, ini):
    tem_if = any(isinstance(no, ast.If) for no in ast.walk(arvore))
    if not tem_if:
        return "Use uma estrutura if com dois-pontos (:) para verificar tensao."
    if not saida.strip():
        return "Exiba uma mensagem com print() dentro do bloco."
    return None


def _eng_4_1(env, ini, saida):
    return ini["energia_base"] + 25


def _ini_4_2(ctx):
    return {"energia_base": ctx["energia"], "tensao": 80}


def _ver_4_2(arvore, saida, env, ini):
    ifs = [no for no in ast.walk(arvore) if isinstance(no, ast.If)]
    if not ifs or not any(no.orelse for no in ifs):
        return "Use tanto if quanto else para tratar os dois cenários de tensao."
    if not saida.strip():
        return "Exiba uma mensagem com print() no bloco executado."
    return None


def _eng_4_2(env, ini, saida):
    return ini["energia_base"] + 30


FASE = {
    "numero": 4,
    "titulo": "O Guardião da Subestação",
    "boas_vindas_aria": "A subestação está prestes a religar a linha principal, mas a tensão pode oscilar. Precisamos de regras automáticas.",
    "missoes": [
        {
            "titulo": "Primeira Checagem com if",
            "objetivo": "Escreva um if testando tensao e exiba uma mensagem com print() dentro do bloco.",
            "secoes": [
                {
                    "titulo": "História",
                    "paragrafos": [
                        "Antes de liberar a corrente para os quarteirões, o sensor mede a variável tensao (120).",
                    ],
                },
                {
                    "titulo": "O que vamos aprender",
                    "paragrafos": [
                        "if (do inglês 'se') faz o programa tomar uma decisão: só executa o bloco de dentro se a condição for verdadeira.",
                        "Em Python, o que pertence ao bloco fica recuado (indentado) com espaços e a linha do if termina com :.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "paragrafos": [
                        "Veja uma regra simples para saber se vale levar guarda-chuva:",
                    ],
                    "exemplo": 'chuva = 1\nif chuva == 1:\n    print("Levar guarda-chuva")',
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Escreva um if comparando tensao com um valor e use print() indentado dentro dele.",
                    ],
                },
            ],
            "inicial": _ini_4_1,
            "verificar": _ver_4_1,
            "energia_final": _eng_4_1,
            "sucesso": "Sensor de tensão configurado! Energia: {energia}.",
            "dicas": [
                "Escreva if tensao >= 100: (ou outra comparação) terminando com :.",
                "Recue o print(...) com espaços na linha seguinte.",
                "Confira se tensao está escrito corretamente.",
            ],
        },
        {
            "titulo": "Plano Alternativo com if e else",
            "objetivo": "Use if e else avaliando tensao (agora em 80) e exiba uma mensagem com print().",
            "secoes": [
                {
                    "titulo": "História",
                    "paragrafos": [
                        "Na nova leitura, tensao caiu para 80. Se o sistema não tiver um plano alternativo, pode ficar sem resposta quando a condição falhar.",
                    ],
                },
                {
                    "titulo": "O que vamos aprender",
                    "paragrafos": [
                        "else (do inglês 'senão') define o que acontece quando a condição do if é falsa.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "paragrafos": [
                        "Exemplo de decisão em um jogo de tabuleiro:",
                    ],
                    "exemplo": 'pontos = 5\nif pontos >= 10:\n    print("Passou de fase")\nelse:\n    print("Continue tentando")',
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Escreva um bloco com if e else para tensao e exiba uma mensagem com print().",
                    ],
                },
            ],
            "inicial": _ini_4_2,
            "verificar": _ver_4_2,
            "energia_final": _eng_4_2,
            "sucesso": "Subestação protegida em ambos os cenários! Energia: {energia}.",
            "dicas": [
                "Depois do bloco indentado do if, escreva else: alinhado à esquerda do if.",
                "Indente o print(...) que fica dentro do else.",
                "Teste a lógica mentalmente com tensao = 80.",
            ],
        },
    ],
}