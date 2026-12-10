# -*- coding: utf-8 -*-
"""Fase 21 - Limites de Carga e Segurança."""
import ast


def _tem_if(arvore):
    return any(isinstance(no, ast.If) for no in ast.walk(arvore))


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_if(arvore):
        return "Usa if e else para verificar se carga >= 70."
    if saida.strip() != "CARGA SEGURA":
        return "Para carga = 75, a saída esperada é CARGA SEGURA."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_if(arvore):
        return "Usa if e else para verificar se temperatura <= 85."
    if saida.strip() != "SUPERAQUECIMENTO":
        return "Para temperatura = 92, a saída deve cair no else e exibir SUPERAQUECIMENTO."
    return None


FASE = {
    "numero": 21,
    "titulo": "Limites de Carga",
    "boas_vindas_aria": "Entrando no terceiro bloco! Vamos reforçar os limites de carga e temperatura da cidade.",
    "missoes": [
        {
            "titulo": "Limite Mínimo de Carga",
            "objetivo": 'Com carga = 75, se carga >= 70 exibe "CARGA SEGURA", senão exibe "CARGA BAIXA".',
            "secoes": [
                {
                    "titulo": "Condição mínima",
                    "paragrafos": [
                        "Usar >= garante que o valor exato do limite (70) também seja aceito como seguro.",
                    ],
                    "exemplo": 'bateria = 70\nif bateria >= 70:\n    print("OK")\nelse:\n    print("BAIXA")',
                }
            ],
            "inicial": lambda ctx: {"energia": ctx["energia"], "carga": 75},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini["energia"] + 30,
            "sucesso": "Limite de carga verificado! Energia atual: {energia}.",
            "dicas": [
                "Escreve if carga >= 70: com dois-pontos.",
                'Dentro do if, exibe "CARGA SEGURA"; no else, exibe "CARGA BAIXA".',
                "Confere a indentação de 4 espaços em ambos os blocos.",
            ],
        },
        {
            "titulo": "Alerta Térmico",
            "objetivo": 'Com temperatura = 92, se temperatura <= 85 exibe "NORMAL", senão exibe "SUPERAQUECIMENTO".',
            "secoes": [
                {
                    "titulo": "Limite máximo",
                    "paragrafos": [
                        "Quando testamos <= 85 como condição normal, qualquer valor acima de 85 entra no else.",
                    ],
                    "exemplo": 'temp = 90\nif temp <= 85:\n    print("NORMAL")\nelse:\n    print("ALTA")',
                }
            ],
            "inicial": lambda ctx: {"energia": ctx["energia"], "temperatura": 92},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini["energia"] + 30,
            "sucesso": "Alerta térmico calibrado! Energia atual: {energia}.",
            "dicas": [
                "Escreve if temperatura <= 85: com dois-pontos.",
                'No else:, escreve print("SUPERAQUECIMENTO").',
                "Verifica as letras maiúsculas da palavra SUPERAQUECIMENTO.",
            ],
        },
    ],
}