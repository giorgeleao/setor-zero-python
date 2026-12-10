# -*- coding: utf-8 -*-
"""Fase 25 - Itens Válidos e Descartados."""
import ast


def _tem_if(arvore):
    return any(isinstance(no, ast.If) for no in ast.walk(arvore))


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_if(arvore):
        return "Usa if e else para contar pacotes válidos e descartados."
    if env.get("validos") != 4 or env.get("descartados") != 1:
        return "Com peso = 12 (entre 5 e 20), validos deve ir para 4 e descartados ficar em 1."
    if saida.strip() != "4 1":
        return "Exibe validos e descartados com print(validos, descartados)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_if(arvore):
        return "Usa if para somar apenas quando sinal > 0."
    if env.get("soma_sinais") != 95:
        return "Com soma_sinais = 70 e sinal = 25, soma_sinais deve chegar a 95."
    if saida.strip() != "95":
        return "Exibe soma_sinais com print(soma_sinais)."
    return None


FASE = {
    "numero": 25,
    "titulo": "Triagem de Dados",
    "boas_vindas_aria": "Separar sinais válidos de ruídos mantém os relatórios da cidade limpos e confiáveis.",
    "missoes": [
        {
            "titulo": "Contagem de Pacotes",
            "objetivo": "Com validos = 3, descartados = 1 e peso = 12: se peso >= 5 and peso <= 20 soma 1 em validos, senão soma 1 em descartados; exibe validos, descartados.",
            "secoes": [
                {
                    "titulo": "Triagem por intervalo",
                    "paragrafos": [
                        "Apenas pacotes dentro da faixa aceitável aumentam o contador de válidos.",
                    ],
                    "exemplo": "ok = 0\nbad = 0\np = 10\nif p >= 5 and p <= 20:\n    ok += 1\nelse:\n    bad += 1\nprint(ok, bad)",
                }
            ],
            "inicial": lambda ctx: {"energia": ctx["energia"], "validos": 3, "descartados": 1, "peso": 12},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini["energia"] + 40,
            "sucesso": "Triagem de pacotes concluída! Energia atual: {energia}.",
            "dicas": [
                "Escreve if peso >= 5 and peso <= 20: com validos += 1.",
                "No else:, escreve descartados += 1.",
                "Mostra ambos com print(validos, descartados).",
            ],
        },
        {
            "titulo": "Soma de Sinais Positivos",
            "objetivo": "Com soma_sinais = 70 e sinal = 25: se sinal > 0 soma sinal em soma_sinais; exibe soma_sinais.",
            "secoes": [
                {
                    "titulo": "Soma condicional",
                    "paragrafos": [
                        "Somar apenas quando a condição passa impede que leituras inválidas alterem o total.",
                    ],
                    "exemplo": "tot = 20\nv = 15\nif v > 0:\n    tot += v\nprint(tot)",
                }
            ],
            "inicial": lambda ctx: {"energia": ctx["energia"], "soma_sinais": 70, "sinal": 25},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini["energia"] + 40,
            "sucesso": "Sinais positivos somados! Energia atual: {energia}.",
            "dicas": [
                "Escreve if sinal > 0: e dentro soma_sinais += sinal.",
                "Fora do if, chama print(soma_sinais).",
                "Confere o nome da variável soma_sinais.",
            ],
        },
    ],
}