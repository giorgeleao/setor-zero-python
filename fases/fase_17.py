# -*- coding: utf-8 -*-
"""Fase 17: Geradores Eólicos — Maior ou menor valor com max() ou min()."""
import ast


def _tem_extremo(arvore):
    return any(
        isinstance(no, ast.Call)
        and isinstance(no.func, ast.Name)
        and no.func.id in ("max", "min")
        for no in ast.walk(arvore)
    )


def _tem_print(arvore):
    return any(
        isinstance(no, ast.Call)
        and isinstance(no.func, ast.Name)
        and no.func.id == "print"
        for no in ast.walk(arvore)
    )


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_extremo(arvore):
        return "Use max(...) ou min(...) para encontrar o maior ou menor valor entre números."
    destaque = env.get("leitura_extrema")
    if not isinstance(destaque, (int, float)) or isinstance(destaque, bool):
        return "Guarde o resultado de max(...) ou min(...) na variável leitura_extrema."
    return None


def _verificar_m2(arvore, saida, env, ini):
    destaque = env.get("leitura_extrema")
    if not isinstance(destaque, (int, float)) or isinstance(destaque, bool):
        return "Defina leitura_extrema usando max(...) ou min(...) antes de imprimir."
    linhas = [linha.strip() for linha in saida.splitlines() if linha.strip()]
    if not _tem_print(arvore) or not linhas:
        return "Use print(leitura_extrema) para exibir o valor no console."
    return None


FASE = {
    "numero": 17,
    "titulo": "Geradores Eólicos",
    "boas_vindas_aria": (
        "Capítulo 2 — Primeiros Passos: A ponte do canal está alinhada. Agora as "
        "turbinas eólicas da colina enviam leituras e precisamos destacar um extremo com max() ou min()."
    ),
    "regras_ast": [
        ["max(...) / min(...)", "Retorna o maior ou o menor valor entre os números informados."],
        ["print(...)", "Mostra o destaque na tela do terminal."],
        ["Sem exec/eval", "Validação segura pela árvore sintática (AST)."],
    ],
    "missoes": [
        {
            "titulo": "Identificar Valor Extremo",
            "objetivo": "Use max(...) ou min(...) entre valores e guarde em leitura_extrema.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 15,
            "sucesso": (
                "O painel destacou a leitura da turbina e ativou o indicador "
                "da colina eólica! Energia atual: {energia}."
            ),
            "dicas": [
                "Chame max(10, 25, 18) ou min(10, 25, 18) e salve em leitura_extrema.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: Ventos na Colina",
                    "paragrafos": [
                        "Três turbinas na colina enviam diferentes potências enquanto o vento ganha força no Setor Zero.",
                        "ARIA explica: 'Com max() você pega o maior valor e com min() você pega o menor.'",
                    ],
                },
                {
                    "titulo": "O que fazer",
                    "paragrafos": [
                        "Use max(...) ou min(...) com alguns números e guarde em leitura_extrema.",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": "pico_vento = max(14, 29, 21)\nprint(pico_vento)",
                },
            ],
        },
        {
            "titulo": "Exibir Destaque no Painel",
            "objetivo": "Mostre leitura_extrema na tela usando print(...).",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 20,
            "sucesso": (
                "O console registrou o valor e conectou a linha eólica "
                "ao Setor Zero! Energia atual: {energia}."
            ),
            "dicas": [
                "Escreva print(leitura_extrema) para mostrar o resultado.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Linha Conectada",
                    "paragrafos": [
                        "O valor extremo já está na variável; agora o terminal precisa exibi-lo.",
                        "ARIA diz: 'Chame print(leitura_extrema) para confirmar a leitura.'",
                    ],
                },
                {
                    "titulo": "O que fazer",
                    "paragrafos": [
                        "Mantenha leitura_extrema e use print(leitura_extrema) para exibir na tela.",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": "menor_marca = min(12, 8, 19)\nprint(menor_marca)",
                },
            ],
        },
    ],
}