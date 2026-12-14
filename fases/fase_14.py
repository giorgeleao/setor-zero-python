# -*- coding: utf-8 -*-
"""Fase 14: Catracas do Metrô — Fatiar texto com slice [:n] no Setor Zero."""
import ast


def _tem_slice(arvore):
    return any(isinstance(no, ast.Slice) for no in ast.walk(arvore))


def _tem_print(arvore):
    return any(
        isinstance(no, ast.Call)
        and isinstance(no.func, ast.Name)
        and no.func.id == "print"
        for no in ast.walk(arvore)
    )


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_slice(arvore):
        return "Use fatiamento com colchetes e dois pontos (como texto[:3]) para recortar parte do texto."
    prefixo = env.get("codigo_estacao")
    if not isinstance(prefixo, str) or not prefixo:
        return "Guarde o trecho recortado na variável codigo_estacao."
    return None


def _verificar_m2(arvore, saida, env, ini):
    prefixo = env.get("codigo_estacao")
    if not isinstance(prefixo, str) or not prefixo:
        return "Defina codigo_estacao usando fatiamento [:n] antes de imprimir."
    linhas = [linha.strip() for linha in saida.splitlines() if linha.strip()]
    if not _tem_print(arvore) or not linhas:
        return "Use print(codigo_estacao) para mostrar o trecho lido na tela."
    return None


FASE = {
    "numero": 14,
    "titulo": "Catracas do Metrô",
    "boas_vindas_aria": (
        "Capítulo 2 — Primeiros Passos: Os mapas estão atualizados. Agora a catraca "
        "do metrô leve lê apenas os primeiros caracteres do bilhete com [:n]."
    ),
    "regras_ast": [
        ["Fatiamento [:n]", "Recorta os primeiros n caracteres de um texto (ex.: bilhete[:3])."],
        ["print(...)", "Exibe o código recortado no terminal."],
        ["Sem exec/eval", "Validação segura pela árvore sintática (AST)."],
    ],
    "missoes": [
        {
            "titulo": "Recortar Prefixo do Bilhete",
            "objetivo": "Use fatiamento [:n] em um texto e guarde o resultado em codigo_estacao.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 15,
            "sucesso": (
                "A catraca leu o prefixo do bilhete e acendeu os sensores "
                "da plataforma! Energia atual: {energia}."
            ),
            "dicas": [
                'Use colchetes com dois pontos, como texto[:3], e guarde em codigo_estacao.',
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: Plataforma do Metrô Leve",
                    "paragrafos": [
                        "Os bilhetes têm um código inicial que identifica a estação de embarque antes do restante do número.",
                        "ARIA explica: 'Fatiar um texto com [:3] pega os três primeiros caracteres sem mexer no resto.'",
                    ],
                },
                {
                    "titulo": "O que fazer",
                    "paragrafos": [
                        "Use fatiamento [:n] em uma string e salve o trecho em codigo_estacao.",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'bilhete = "MTR-772"\nprefixo = bilhete[:3]\nprint(prefixo)',
                },
            ],
        },
        {
            "titulo": "Exibir Código na Catraca",
            "objetivo": "Mostre codigo_estacao na tela usando print(...).",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 20,
            "sucesso": (
                "O visor da catraca exibiu o código e liberou o acesso "
                "ao embarque! Energia atual: {energia}."
            ),
            "dicas": [
                "Escreva print(codigo_estacao) para mostrar o recorte na saída.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Embarque Liberado",
                    "paragrafos": [
                        "O prefixo foi recortado; agora o visor da catraca precisa mostrar o código lido.",
                        "ARIA diz: 'Chame print(codigo_estacao) para concluir a leitura.'",
                    ],
                },
                {
                    "titulo": "O que fazer",
                    "paragrafos": [
                        "Mantenha codigo_estacao e chame print(codigo_estacao) para exibir na tela.",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'passe = "Z01-900"\nparte = passe[:3]\nprint(parte)',
                },
            ],
        },
    ],
}