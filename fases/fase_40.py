# -*- coding: utf-8 -*-
"""Fase 40 - Funções da Metrópole (def e return)."""
import ast


def _tem_def(arvore, nome):
    for no in ast.walk(arvore):
        if isinstance(no, ast.FunctionDef) and no.name == nome:
            return True
    return False


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_def(arvore, "calcular_total"):
        return "Cria a função def calcular_total():"
    if not any(isinstance(no, ast.Return) for no in ast.walk(arvore)):
        return "Usa return dentro de calcular_total() para devolver base + bonus."
    if env.get("resultado") != 180 or saida.strip() != "180":
        return "Com base = 140 e bonus = 40, retorna base + bonus, chama calcular_total() e exibe resultado."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_def(arvore, "estado_cidade"):
        return "Cria a função def estado_cidade():"
    if not any(isinstance(no, ast.Return) for no in ast.walk(arvore)):
        return "Usa return dentro de estado_cidade() para devolver 'METROPOLE ATIVA'."
    if env.get("resultado") != "METROPOLE ATIVA" or saida.strip() != "METROPOLE ATIVA":
        return 'Retorna "METROPOLE ATIVA" dentro de estado_cidade(), chama a função e exibe resultado.'
    return None


FASE = {
    "numero": 40,
    "titulo": "Funções da Metrópole II",
    "boas_vindas_aria": "Fechando o quarto bloco de 10 fases! Vamos consolidar funções com def e return.",
    "missoes": [
        {
            "titulo": "Total com Return",
            "objetivo": "Com base = 140 e bonus = 40, cria def calcular_total(): que faz return base + bonus, chama calcular_total() e exibe print(resultado).",
            "secoes": [
                {
                    "titulo": "Devolvendo o cálculo com return",
                    "paragrafos": [
                        "A função devolve o valor com return; em seguida, chamamos a função e exibimos resultado.",
                    ],
                    "exemplo": "a = 60\nb = 20\ndef somar():\n    return a + b\n\nsomar()\nprint(resultado)",
                }
            ],
            "inicial": lambda ctx: {"energia": ctx["energia"], "base": 140, "bonus": 40},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini["energia"] + 60,
            "sucesso": "Total calculado via função! Energia atual: {energia}.",
            "dicas": [
                "Escreve def calcular_total(): e, com 4 espaços, return base + bonus.",
                "Fora da função, chama calcular_total().",
                "Depois exibe print(resultado).",
            ],
        },
        {
            "titulo": "Status da Metrópole",
            "objetivo": 'Cria def estado_cidade(): que faz return "METROPOLE ATIVA", chama estado_cidade() e exibe print(resultado).',
            "secoes": [
                {
                    "titulo": "Retornando texto com return",
                    "paragrafos": [
                        "Funções também podem devolver mensagens em texto para o sistema.",
                    ],
                    "exemplo": 'def aviso():\n    return "ONLINE"\n\naviso()\nprint(resultado)',
                }
            ],
            "inicial": lambda ctx: {"energia": ctx["energia"]},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini["energia"] + 60,
            "sucesso": "Quarto bloco de 10 fases concluído! O Setor Zero alcançou 40 fases modulares. Energia atual: {energia}.",
            "dicas": [
                'Dentro de def estado_cidade(): escreve return "METROPOLE ATIVA".',
                "Chama estado_cidade() na linha seguinte fora da função.",
                "Exibe print(resultado) ao final.",
            ],
        },
    ],
}