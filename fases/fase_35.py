# -*- coding: utf-8 -*-
"""Fase 35 - Contagem por Código de Setor."""
import ast


def _tem_if(arvore):
    return any(isinstance(no, ast.If) for no in ast.walk(arvore))


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_if(arvore):
        return "Usa if / elif / else para somar no contador do código correspondente."
    if env.get("cod1") != 1 or env.get("cod2") != 2 or env.get("outros") != 0:
        return "Com codigo = 2, cod2 deve subir para 2."
    if saida.strip() != "1 2 0":
        return "Exibe cod1, cod2 e outros com print(cod1, cod2, outros)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_if(arvore):
        return "Usa if / elif / else para contabilizar o código."
    if env.get("cod1") != 2 or env.get("cod2") != 1 or env.get("outros") != 1:
        return "Com codigo = 9, outros deve ir para 1 mantendo cod1 = 2 e cod2 = 1."
    if saida.strip() != "2 1 1":
        return "Exibe cod1, cod2 e outros com print(cod1, cod2, outros)."
    return None


FASE = {
    "numero": 35,
    "titulo": "Códigos de Rede",
    "boas_vindas_aria": "Cada código identifica um tipo de ocorrência na rede. Vamos separar os totais com clareza.",
    "missoes": [
        {
            "titulo": "Código 1 e Código 2",
            "objetivo": "Com cod1 = 1, cod2 = 1, outros = 0 e codigo = 2: soma 1 em cod1 se codigo == 1, elif codigo == 2 soma 1 em cod2, else soma 1 em outros; exibe print(cod1, cod2, outros).",
            "secoes": [
                {
                    "titulo": "Contadores por código",
                    "paragrafos": [
                        "Cada código numérico incrementa apenas a sua respectiva variável.",
                    ],
                    "exemplo": "a = 0\nb = 0\no = 0\nc = 2\nif c == 1:\n    a += 1\nelif c == 2:\n    b += 1\nelse:\n    o += 1",
                }
            ],
            "inicial": lambda ctx: {
                "energia": ctx["energia"],
                "cod1": 1,
                "cod2": 1,
                "outros": 0,
                "codigo": 2,
            },
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini["energia"] + 40,
            "sucesso": "Código de rede apurado! Energia atual: {energia}.",
            "dicas": [
                "Escreve if codigo == 1:, elif codigo == 2: e else:.",
                "Soma += 1 no contador correspondente a cada caso.",
                "Exibe print(cod1, cod2, outros) ao final.",
            ],
        },
        {
            "titulo": "Encaminhando para Outros",
            "objetivo": "Com cod1 = 2, cod2 = 1, outros = 0 e codigo = 9: soma 1 em cod1 se codigo == 1, elif codigo == 2 soma 1 em cod2, else soma 1 em outros; exibe print(cod1, cod2, outros).",
            "secoes": [
                {
                    "titulo": "Tratando códigos fora de 1 e 2",
                    "paragrafos": [
                        "Quando o código não é 1 nem 2, o bloco else: assume e soma em outros.",
                    ],
                    "exemplo": "c = 5\nif c == 1:\n    pass\nelif c == 2:\n    pass\nelse:\n    outros += 1",
                }
            ],
            "inicial": lambda ctx: {
                "energia": ctx["energia"],
                "cod1": 2,
                "cod2": 1,
                "outros": 0,
                "codigo": 9,
            },
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini["energia"] + 40,
            "sucesso": "Ocorrências classificadas no painel! Energia atual: {energia}.",
            "dicas": [
                "Testa codigo == 1 e codigo == 2 antes do else:.",
                "No else:, faz outros += 1.",
                "Mostra os três valores com print(cod1, cod2, outros).",
            ],
        },
    ],
}