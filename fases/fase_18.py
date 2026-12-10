# -*- coding: utf-8 -*-
"""Fase 18 - Critério com Desempate e Sentinela."""
import ast


def _tem_if(arvore):
    return any(isinstance(no, ast.If) for no in ast.walk(arvore))


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_if(arvore):
        return "Usa if para verificar se novo_tempo >= maior_tempo (mantendo o primeiro em empate)."
    if env.get("maior_tempo") != 40 or env.get("dono") != "Alpha":
        return "Em empate (40 == 40), usando > estrito, o primeiro (Alpha) permanece."
    if saida.strip() != "Alpha 40":
        return "Exibe dono e maior_tempo com print(dono, maior_tempo)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_if(arvore):
        return "Usa if para ignorar leitura inválida (-1) e atualizar quando leitura > 0."
    if env.get("leitura_valida") != 65:
        return "Como leitura é 65 (diferente de -1), leitura_valida deve ser 65."
    if saida.strip() != "65":
        return "Exibe leitura_valida com print(leitura_valida)."
    return None


FASE = {
    "numero": 18,
    "titulo": "Regras de Desempate",
    "boas_vindas_aria": "Em sistemas reais, surgem empates e leituras de sentinela como -1. Vamos tratar esses casos.",
    "missoes": [
        {
            "titulo": "Empate Mantendo o Primeiro",
            "objetivo": 'Com maior_tempo = 40, dono = "Alpha", novo_tempo = 40 e candidato = "Beta": se novo_tempo > maior_tempo atualiza maior_tempo e dono; exibe dono, maior_tempo.',
            "secoes": [
                {
                    "titulo": "Maior estrito (>) vs maior ou igual (>=)",
                    "paragrafos": [
                        "Usar > faz a troca apenas quando o novo valor é estritamente maior, preservando quem chegou primeiro em caso de empate.",
                    ],
                    "exemplo": 'rec = 10\nnome = "A"\nif 10 > rec:\n    rec = 10\n    nome = "B"\nprint(nome, rec)',
                }
            ],
            "inicial": lambda ctx: {
                "energia": ctx["energia"],
                "maior_tempo": 40,
                "dono": "Alpha",
                "novo_tempo": 40,
                "candidato": "Beta",
            },
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini["energia"] + 50,
            "sucesso": "Regra de desempate aplicada! Energia atual: {energia}.",
            "dicas": [
                "Escreve if novo_tempo > maior_tempo: (com > estrito).",
                "Dentro do if, atualiza maior_tempo = novo_tempo e dono = candidato.",
                "Exibe print(dono, maior_tempo).",
            ],
        },
        {
            "titulo": "Ignorando Sentinela -1",
            "objetivo": "Com leitura_valida = 0 e leitura = 65: se leitura != -1, guarda leitura_valida = leitura e exibe leitura_valida.",
            "secoes": [
                {
                    "titulo": "Valor sentinela",
                    "paragrafos": [
                        "Às vezes -1 indica 'sem leitura' ou 'encerrar'. Testar != -1 evita tratar o sentinela como dado comum.",
                    ],
                    "exemplo": "val = 0\nentrada = 25\nif entrada != -1:\n    val = entrada\nprint(val)",
                }
            ],
            "inicial": lambda ctx: {"energia": ctx["energia"], "leitura_valida": 0, "leitura": 65},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini["energia"] + 50,
            "sucesso": "Filtro de sentinela configurado! Energia atual: {energia}.",
            "dicas": [
                "Escreve if leitura != -1: com dois-pontos.",
                "Dentro do if, faz leitura_valida = leitura.",
                "Exibe print(leitura_valida).",
            ],
        },
    ],
}