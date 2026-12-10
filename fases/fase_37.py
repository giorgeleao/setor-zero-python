# -*- coding: utf-8 -*-
"""Fase 37 - Top 2 Valores em Leitura."""
import ast


def _tem_if(arvore):
    return any(isinstance(no, ast.If) for no in ast.walk(arvore))


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_if(arvore):
        return "Usa if para verificar se novo > primeiro."
    if env.get("primeiro") != 130 or env.get("segundo") != 100:
        return "Com primeiro = 100, segundo = 75 e novo = 130: primeiro deve ir para 130 e segundo para 100."
    if saida.strip() != "130 100":
        return "Exibe primeiro e segundo com print(primeiro, segundo)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_if(arvore):
        return "Usa if / elif para atualizar primeiro ou segundo."
    if env.get("primeiro") != 140 or env.get("segundo") != 115:
        return "Com primeiro = 140, segundo = 90 e novo = 115: primeiro fica 140 e segundo vira 115."
    if saida.strip() != "140 115":
        return "Exibe primeiro e segundo com print(primeiro, segundo)."
    return None


FASE = {
    "numero": 37,
    "titulo": "Dupla de Ponta",
    "boas_vindas_aria": "Vamos manter os dois maiores valores do setor sempre organizados: o líder e o vice-líder.",
    "missoes": [
        {
            "titulo": "Novo Líder na Dupla",
            "objetivo": "Com primeiro = 100, segundo = 75 e novo = 130: se novo > primeiro, faz segundo = primeiro e primeiro = novo; exibe print(primeiro, segundo).",
            "secoes": [
                {
                    "titulo": "Promovendo o antigo primeiro",
                    "paragrafos": [
                        "Quando novo supera primeiro, o antigo primeiro desce para segundo antes de receber novo.",
                    ],
                    "exemplo": "a = 50\nb = 30\nn = 70\nif n > a:\n    b = a\n    a = n\nprint(a, b)",
                }
            ],
            "inicial": lambda ctx: {
                "energia": ctx["energia"],
                "primeiro": 100,
                "segundo": 75,
                "novo": 130,
            },
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini["energia"] + 45,
            "sucesso": "Dupla de ponta atualizada com o novo líder! Energia atual: {energia}.",
            "dicas": [
                "Dentro de if novo > primeiro:, faz primeiro segundo = primeiro.",
                "Depois faz primeiro = novo.",
                "Exibe print(primeiro, segundo) ao final.",
            ],
        },
        {
            "titulo": "Novo Vice-Líder",
            "objetivo": "Com primeiro = 140, segundo = 90 e novo = 115: se novo > primeiro atualiza ambos; elif novo > segundo atualiza segundo = novo; exibe print(primeiro, segundo).",
            "secoes": [
                {
                    "titulo": "Entrando apenas no segundo lugar",
                    "paragrafos": [
                        "Se novo é menor que primeiro mas maior que segundo, apenas segundo muda.",
                    ],
                    "exemplo": "a = 90\nb = 40\nn = 65\nif n > a:\n    b = a\n    a = n\nelif n > b:\n    b = n\nprint(a, b)",
                }
            ],
            "inicial": lambda ctx: {
                "energia": ctx["energia"],
                "primeiro": 140,
                "segundo": 90,
                "novo": 115,
            },
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini["energia"] + 45,
            "sucesso": "Vice-líder atualizado na rede! Energia atual: {energia}.",
            "dicas": [
                "Escreve if novo > primeiro: e elif novo > segundo:.",
                "No elif, faz segundo = novo.",
                "Mostra print(primeiro, segundo) ao final.",
            ],
        },
    ],
}