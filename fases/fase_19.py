# -*- coding: utf-8 -*-
"""Fase 19: Bateria Noturna — Comparação maior ou igual (>=) no Setor Zero."""
import ast


def _tem_maior_igual(arvore):
    return any(
        isinstance(no, ast.Compare) and any(isinstance(op, ast.GtE) for op in no.ops)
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
    if not _tem_maior_igual(arvore):
        return "Use o operador >= para testar se um valor é maior ou igual ao limite."
    if env.get("meta_ok") is not True:
        return "Faça a comparação com >= resultar em True na variável meta_ok."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if env.get("meta_ok") is not True:
        return "Defina meta_ok = True usando >= antes de imprimir."
    linhas = [linha.strip() for linha in saida.splitlines() if linha.strip()]
    if not _tem_print(arvore) or not linhas:
        return "Use print(meta_ok) para mostrar o resultado na tela."
    return None


FASE = {
    "numero": 19,
    "titulo": "Bateria Noturna",
    "boas_vindas_aria": (
        "Capítulo 2 — Primeiros Passos: A comporta de irrigação já funciona. Agora "
        "o banco de baterias precisa verificar se atingiu a meta mínima com >=."
    ),
    "regras_ast": [
        [">=", "Retorna True quando o valor da esquerda é maior ou igual ao da direita."],
        ["print(...)", "Exibe o resultado da checagem no console."],
        ["Sem exec/eval", "Validação segura pela árvore sintática (AST)."],
    ],
    "missoes": [
        {
            "titulo": "Checar Meta com >=",
            "objetivo": "Use >= em uma comparação e deixe meta_ok igual a True.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 15,
            "sucesso": (
                "A bateria atingiu o nível mínimo e liberou a iluminação noturna "
                "da praça! Energia atual: {energia}."
            ),
            "dicas": [
                "Use >= (maior ou igual) e salve o resultado em meta_ok.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: Preparando a Noite",
                    "paragrafos": [
                        "Quando o sol baixa no Setor Zero, as baterias precisam ter pelo menos a carga mínima exigida pelo protocolo.",
                        "ARIA explica: 'O operador >= confere se o valor chegou ao limite ou passou dele.'",
                    ],
                },
                {
                    "titulo": "O que fazer",
                    "paragrafos": [
                        "Crie uma variável com a carga e use >= para deixar meta_ok como True.",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": "chuva = 1\nif chuva >= 1:\n    print(\"Levar guarda-chuva\")",
                },
            ],
        },
        {
            "titulo": "Mostrar Meta no Console",
            "objetivo": "Exiba meta_ok na tela usando print(...).",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 20,
            "sucesso": (
                "O painel confirmou meta_ok e acendeu os postes da ronda "
                "noturna! Energia atual: {energia}."
            ),
            "dicas": [
                "Escreva print(meta_ok) para mostrar True na saída.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Luz Noturna",
                    "paragrafos": [
                        "Com a meta confirmada, o painel aguarda o sinal na tela para ativar o modo noturno.",
                        "ARIA diz: 'Chame print(meta_ok) para concluir a verificação.'",
                    ],
                },
                {
                    "titulo": "O que fazer",
                    "paragrafos": [
                        "Mantenha meta_ok = True e chame print(meta_ok) para exibir na tela.",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": "chuva = 1\nif chuva >= 1:\n    print(\"Levar guarda-chuva\")",
                },
            ],
        },
    ],
}