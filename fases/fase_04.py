# -*- coding: utf-8 -*-
"""Fase 04 - Distribuição e Acumuladores (//, %, +=, -=)."""
import ast


def _tem_no(arvore, tipo):
    return any(isinstance(no, tipo) for no in ast.walk(arvore))


def _verificar_m1(arvore, saida, env, ini):
    if not (_tem_no(arvore, ast.FloorDiv) and _tem_no(arvore, ast.Mod)):
        return "Usa // para divisão inteira e % para o resto da divisão."
    if env.get("blocos") != 4 or env.get("sobra") != 10:
        return "Calcula blocos = celulas // por_bloco e sobra = celulas % por_bloco."
    if saida.strip() != "4 10":
        return "Exibe blocos e sobra com print(blocos, sobra)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_no(arvore, ast.AugAssign):
        return "Usa o operador += ou -= para atualizar a variável bateria."
    if env.get("bateria") != 85:
        return "A bateria começa em 60; soma 40 (+=) e subtrai 15 (-=) para chegar a 85."
    if saida.strip() != "85":
        return "Exibe o valor final de bateria com print(bateria)."
    return None


FASE = {
    "numero": 4,
    "titulo": "Distribuição Exata",
    "boas_vindas_aria": "Vamos dividir lotes de células de energia sem desperdício e atualizar contadores.",
    "missoes": [
        {
            "titulo": "Lotes e Sobra",
            "objetivo": "Com celulas = 130 e por_bloco = 30, calcula blocos = celulas // por_bloco e sobra = celulas % por_bloco, exibindo ambos.",
            "secoes": [
                {
                    "titulo": "Divisão inteira e resto",
                    "paragrafos": [
                        "// (divisão inteira) devolve apenas a parte inteira da divisão.",
                        "% (módulo/resto) devolve o que sobrou da divisão.",
                    ],
                    "exemplo": "inteiro = 10 // 3\nresto = 10 % 3\nprint(inteiro, resto)",
                }
            ],
            "inicial": lambda ctx: {"energia": ctx["energia"], "celulas": 130, "por_bloco": 30},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini["energia"] + 40,
            "sucesso": "Distribuição concluída! O Parque de Energia entrou em funcionamento. Energia atual: {energia}.",
            "dicas": [
                "Para blocos inteiros, usa duas barras: blocos = celulas // por_bloco.",
                "Para o que sobra, usa porcentagem: sobra = celulas % por_bloco.",
                "Mostra os dois valores na mesma linha: print(blocos, sobra).",
            ],
        },
        {
            "titulo": "Atualização de Bateria",
            "objetivo": "A variável bateria começa em 60. Soma 40 usando +=, subtrai 15 usando -= e exibe bateria.",
            "secoes": [
                {
                    "titulo": "Operadores += e -=",
                    "paragrafos": [
                        "bateria += 10 é um atalho para bateria = bateria + 10.",
                        "bateria -= 5 é um atalho para bateria = bateria - 5.",
                    ],
                    "exemplo": "pontos = 20\npontos += 15\npontos -= 5\nprint(pontos)",
                }
            ],
            "inicial": lambda ctx: {"energia": ctx["energia"], "bateria": 60},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini["energia"] + 40,
            "sucesso": "Bateria estabilizada! O Centro de Dados está online. Energia atual: {energia}.",
            "dicas": [
                "Não reescrevas bateria = 60; ela já começa com 60.",
                "Escreve bateria += 40 e na linha seguinte bateria -= 15.",
                "Por fim, chama print(bateria).",
            ],
        },
    ],
}