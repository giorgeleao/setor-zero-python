# -*- coding: utf-8 -*-
"""Fase 30 - Funções de Controle (def e return)."""
import ast


def _tem_def(arvore, nome):
    for no in ast.walk(arvore):
        if isinstance(no, ast.FunctionDef) and no.name == nome:
            return True
    return False


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_def(arvore, "somar_capacidade"):
        return "Cria a função def somar_capacidade():"
    if not any(isinstance(no, ast.Return) for no in ast.walk(arvore)):
        return "Usa return dentro de somar_capacidade() para devolver a + b."
    if env.get("resultado") != 150 or saida.strip() != "150":
        return "Com a = 90 e b = 60, retorna a + b, chama somar_capacidade() e exibe resultado."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_def(arvore, "mensagem_setor"):
        return "Cria a função def mensagem_setor():"
    if not any(isinstance(no, ast.Return) for no in ast.walk(arvore)):
        return "Usa return dentro de mensagem_setor() para devolver 'SETOR PRONTO'."
    if env.get("resultado") != "SETOR PRONTO" or saida.strip() != "SETOR PRONTO":
        return 'Retorna "SETOR PRONTO" dentro de mensagem_setor(), chama a função e exibe resultado.'
    return None


FASE = {
    "numero": 30,
    "titulo": "Funções de Controle",
    "boas_vindas_aria": "Fechando o terceiro bloco de 10 fases! Vamos consolidar funções com def e return.",
    "missoes": [
        {
            "titulo": "Soma por Função",
            "objetivo": "Com a = 90 e b = 60, cria def somar_capacidade(): que faz return a + b, chama somar_capacidade() e exibe resultado.",
            "secoes": [
                {
                    "titulo": "Reaproveitando cálculos com def",
                    "paragrafos": [
                        "A função calcula e devolve o valor com return; depois, chamamos a função e exibimos resultado.",
                    ],
                    "exemplo": "x = 25\ny = 15\ndef somar():\n    return x + y\n\nsomar()\nprint(resultado)",
                }
            ],
            "inicial": lambda ctx: {"energia": ctx["energia"], "a": 90, "b": 60},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini["energia"] + 60,
            "sucesso": "Capacidade calculada via função! Energia atual: {energia}.",
            "dicas": [
                "Escreve def somar_capacidade(): e, recuado, return a + b.",
                "Fora da função, chama somar_capacidade().",
                "Em seguida, escreve print(resultado).",
            ],
        },
        {
            "titulo": "Retorno de Mensagem",
            "objetivo": 'Cria def mensagem_setor(): que faz return "SETOR PRONTO", chama mensagem_setor() e exibe resultado.',
            "secoes": [
                {
                    "titulo": "Devolvendo texto com return",
                    "paragrafos": [
                        "Assim como números, textos também podem ser devolvidos por return.",
                    ],
                    "exemplo": 'def aviso():\n    return "ATIVO"\n\naviso()\nprint(resultado)',
                }
            ],
            "inicial": lambda ctx: {"energia": ctx["energia"]},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini["energia"] + 60,
            "sucesso": "Terceiro bloco de 10 fases concluído! A rede do Setor Zero segue firme rumo à metrópole. Energia atual: {energia}.",
            "dicas": [
                'Dentro de def mensagem_setor(): escreve return "SETOR PRONTO".',
                "Chama mensagem_setor() na linha seguinte fora da função.",
                "Mostra o retorno com print(resultado).",
            ],
        },
    ],
}