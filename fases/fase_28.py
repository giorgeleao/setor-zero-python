# -*- coding: utf-8 -*-
"""Fase 28 - Desempate e Valores Sentinela."""
import ast


def _tem_if(arvore):
    return any(isinstance(no, ast.If) for no in ast.walk(arvore))


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_if(arvore):
        return "Usa if com > estrito para manter o primeiro registro em empate."
    if env.get("recorde") != 50 or env.get("unidade") != "Unidade A":
        return "Em empate (50 == 50), > estrito mantém Unidade A e recorde 50."
    if saida.strip() != "Unidade A 50":
        return "Exibe unidade e recorde com print(unidade, recorde)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_if(arvore):
        return "Usa if para verificar se leitura != -1."
    if env.get("ultimo_valido") != 77:
        return "Como leitura é 77 (diferente de -1), ultimo_valido deve ser 77."
    if saida.strip() != "77":
        return "Exibe ultimo_valido com print(ultimo_valido)."
    return None


FASE = {
    "numero": 28,
    "titulo": "Precisão de Registros",
    "boas_vindas_aria": "Vamos garantir que empates e códigos de parada (-1) sejam tratados exatamente como esperado.",
    "missoes": [
        {
            "titulo": "Prioridade por Ordem de Chegada",
            "objetivo": 'Com recorde = 50, unidade = "Unidade A", valor = 50 e candidata = "Unidade B": se valor > recorde atualiza recorde e unidade; exibe unidade, recorde.',
            "secoes": [
                {
                    "titulo": "Evitando troca indevida no empate",
                    "paragrafos": [
                        "Usar > garante que só um valor maior substitui o registro atual.",
                    ],
                    "exemplo": 'm = 10\nn = "Primeiro"\nif 10 > m:\n    m = 10\n    n = "Segundo"\nprint(n, m)',
                }
            ],
            "inicial": lambda ctx: {
                "energia": ctx["energia"],
                "recorde": 50,
                "unidade": "Unidade A",
                "valor": 50,
                "candidata": "Unidade B",
            },
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini["energia"] + 50,
            "sucesso": "Ordem de chegada preservada! Energia atual: {energia}.",
            "dicas": [
                "Escreve if valor > recorde: com dois-pontos.",
                "Dentro do if, faz recorde = valor e unidade = candidata.",
                "Exibe print(unidade, recorde) ao final.",
            ],
        },
        {
            "titulo": "Leitura Válida vs Sentinela",
            "objetivo": "Com ultimo_valido = 0 e leitura = 77: se leitura != -1, guarda ultimo_valido = leitura e exibe ultimo_valido.",
            "secoes": [
                {
                    "titulo": "Filtrando -1",
                    "paragrafos": [
                        "A comparação != -1 confirma que a leitura não é o marcador de parada.",
                    ],
                    "exemplo": "val = 0\nentrada = 12\nif entrada != -1:\n    val = entrada\nprint(val)",
                }
            ],
            "inicial": lambda ctx: {"energia": ctx["energia"], "ultimo_valido": 0, "leitura": 77},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini["energia"] + 50,
            "sucesso": "Leitura válida armazenada! Energia atual: {energia}.",
            "dicas": [
                "Escreve if leitura != -1: com dois-pontos.",
                "Dentro do if, faz ultimo_valido = leitura.",
                "Exibe print(ultimo_valido).",
            ],
        },
    ],
}