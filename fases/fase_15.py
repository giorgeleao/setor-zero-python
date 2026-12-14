# -*- coding: utf-8 -*-
"""Fase 15: Estufa Hidropônica — Arredondar valores com round() no Setor Zero."""
import ast


def _tem_chamada(arvore, nome_func):
    return any(
        isinstance(no, ast.Call)
        and isinstance(no.func, ast.Name)
        and no.func.id == nome_func
        for no in ast.walk(arvore)
    )


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_chamada(arvore, "round"):
        return "Use round(...) para arredondar um número decimal."
    val = env.get("temp_arredondada")
    if not isinstance(val, (int, float)) or isinstance(val, bool):
        return "Guarde o número arredondado na variável temp_arredondada."
    return None


def _verificar_m2(arvore, saida, env, ini):
    val = env.get("temp_arredondada")
    if not isinstance(val, (int, float)) or isinstance(val, bool):
        return "Defina temp_arredondada usando round(...) antes de imprimir."
    linhas = [linha.strip() for linha in saida.splitlines() if linha.strip()]
    if not _tem_chamada(arvore, "print") or not linhas:
        return "Use print(temp_arredondada) para exibir o valor no painel."
    return None


FASE = {
    "numero": 15,
    "titulo": "Estufa Hidropônica",
    "boas_vindas_aria": (
        "Capítulo 2 — Primeiros Passos: A catraca do metrô está operando. Agora a "
        "estufa precisa arredondar leituras decimais de temperatura com round()."
    ),
    "regras_ast": [
        ["round(...)", "Arredonda um número decimal para inteiro ou para o número de casas escolhido."],
        ["print(...)", "Exibe o valor arredondado no terminal."],
        ["Sem exec/eval", "Validação segura pela árvore sintática (AST)."],
    ],
    "missoes": [
        {
            "titulo": "Arredondar Temperatura",
            "objetivo": "Use round(...) em um número decimal e guarde em temp_arredondada.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 15,
            "sucesso": (
                "O controlador arredondou a temperatura e ligou os aspersores "
                "da estufa! Energia atual: {energia}."
            ),
            "dicas": [
                "Chame round(24.68, 1) ou round(24.68) e salve em temp_arredondada.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: Cultivo em Crescimento",
                    "paragrafos": [
                        "As mudas da estufa comunitária precisam de clima estável, mas os sensores enviam várias casas decimais.",
                        "ARIA explica: 'A função round() simplifica números decimais para facilitar a leitura do painel.'",
                    ],
                },
                {
                    "titulo": "O que fazer",
                    "paragrafos": [
                        "Use round(...) sobre um valor decimal e guarde o resultado em temp_arredondada.",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": "umidade = 68.46\najuste = round(umidade, 1)\nprint(ajuste)",
                },
            ],
        },
        {
            "titulo": "Mostrar Temperatura no Visor",
            "objetivo": "Exiba temp_arredondada na tela usando print(...).",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 20,
            "sucesso": (
                "O visor da estufa mostrou a temperatura limpa e estabilizou "
                "a ventilação interna! Energia atual: {energia}."
            ),
            "dicas": [
                "Escreva print(temp_arredondada) para exibir no terminal.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Clima Equilibrado",
                    "paragrafos": [
                        "Com a leitura arredondada, o painel precisa mostrar o valor para a equipe agrícola.",
                        "ARIA diz: 'Chame print(temp_arredondada) para concluir o ajuste.'",
                    ],
                },
                {
                    "titulo": "O que fazer",
                    "paragrafos": [
                        "Mantenha temp_arredondada e use print(temp_arredondada) para mostrar na tela.",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": "media = 19.84\nvalor = round(media)\nprint(valor)",
                },
            ],
        },
    ],
}