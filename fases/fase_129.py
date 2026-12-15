# -*- coding: utf-8 -*-
"""Fase 129 — Montar diagnósticos textuais a partir de regras e limiares."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "pressao": 95, "limite": 80}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Use if / else para exibir um diagnóstico com print() comparando pressao e limite."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "leituras": [70, 85, 60, 92], "limite": 80}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Monte uma lista de diagnósticos ('ALTO' ou 'OK') para cada valor de leituras e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 129,
    "titulo": "Diagnóstico de Rede",
    "conceito_logica": "Traduzir comparações numéricas em mensagens de diagnóstico claras",
    "boas_vindas_aria": "Fase 129: transformar números em diagnósticos ajuda a operar a cidade com rapidez.",
    "missoes": [
        {
            "titulo": "Diagnosticar pressao em relação ao limite",
            "objetivo": "Se pressao > limite, exiba \"Pressao acima do limite\"; senão, \"Pressao normal\" com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Comparar uma medição contra um limite com if / else traduz números em orientação direta."]},
                {"titulo": "História e contexto", "paragrafos": ["Temos pressao = 95 e limite = 80. Gere o diagnóstico correspondente."]},
                {"titulo": "Exemplo neutro", "exemplo": 'nivel = 50\nmaximo = 60\nif nivel > maximo:\n    print("Acima")\nelse:\n    print("Dentro")'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Compare pressao e limite com if / else e imprima o diagnóstico com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Diagnóstico emitido! Energia atual: {energia}.",
            "dicas": ["Use if pressao > limite: para imprimir a mensagem de alerta e else: para o caso normal."],
        },
        {
            "titulo": "Gerar lista de diagnósticos ('ALTO' / 'OK') para leituras",
            "objetivo": "Use [\"ALTO\" if v > limite else \"OK\" for v in leituras] e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar a regra de limiar em cada elemento de uma lista produz um vetor de diagnósticos."]},
                {"titulo": "História e contexto", "paragrafos": ["Classifique cada item de leituras = [70, 85, 60, 92] contra limite = 80."]},
                {"titulo": "Exemplo neutro", "exemplo": 'vals = [10, 30]\ncorte = 20\nprint(["ALTO" if x > corte else "OK" for x in vals])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Gere a lista de diagnósticos para leituras e exiba com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Vetor de diagnósticos pronto! Energia atual: {energia}.",
            "dicas": ["Use [\"ALTO\" if v > limite else \"OK\" for v in leituras] dentro de print()."],
        },
    ],
}