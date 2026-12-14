# -*- coding: utf-8 -*-
"""Fase 11: Cadastro de Moradores — Limpar bordas com .strip() no Setor Zero."""
import ast


def _tem_metodo(arvore, nome_metodo):
    return any(
        isinstance(no, ast.Call)
        and isinstance(no.func, ast.Attribute)
        and no.func.attr == nome_metodo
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
    if not _tem_metodo(arvore, "strip"):
        return "Use .strip() para remover espaços extras no começo e no fim de um texto."
    ficha = env.get("ficha_limpa")
    if not isinstance(ficha, str) or not ficha or ficha != ficha.strip():
        return "Guarde o texto sem espaços nas pontas na variável ficha_limpa."
    return None


def _verificar_m2(arvore, saida, env, ini):
    ficha = env.get("ficha_limpa")
    if not isinstance(ficha, str) or not ficha or ficha != ficha.strip():
        return "Defina ficha_limpa usando .strip() antes de imprimir."
    linhas = [linha.strip() for linha in saida.splitlines() if linha.strip()]
    if not _tem_print(arvore) or not linhas:
        return "Use print(ficha_limpa) para mostrar o cadastro limpo na tela."
    return None


FASE = {
    "numero": 11,
    "titulo": "Cadastro de Moradores",
    "boas_vindas_aria": (
        "Capítulo 2 — Primeiros Passos: Com o rádio operando, o posto de acolhimento "
        "do Setor Zero começa a cadastrar moradores, mas o teclado deixa espaços extras."
    ),
    "regras_ast": [
        [".strip()", "Remove espaços em branco sobrando nas pontas de um texto."],
        ["print(...)", "Exibe o texto limpo no console."],
        ["Sem exec/eval", "Validação segura pela árvore sintática (AST)."],
    ],
    "missoes": [
        {
            "titulo": "Aparar Espaços da Ficha",
            "objetivo": "Use .strip() em um texto com espaços nas pontas e guarde em ficha_limpa.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 15,
            "sucesso": (
                "A ficha entrou limpa no sistema e ativou o balcão de atendimento "
                "do posto comunitário! Energia atual: {energia}."
            ),
            "dicas": [
                'Crie um texto com espaços nas bordas, como "  morador  ", e chame .strip().',
                "Salve em ficha_limpa.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: O Posto de Acolhimento",
                    "paragrafos": [
                        "Os primeiros moradores chegam ao posto do Setor Zero para registrar presença, mas a digitação chega cheia de espaços nas pontas.",
                        "ARIA comenta: 'O método .strip() apara os espaços extras no início e no fim do texto.'",
                    ],
                },
                {
                    "titulo": "O que fazer",
                    "paragrafos": [
                        "Aplique .strip() a um texto e guarde o resultado em ficha_limpa.",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'entrada = "  oficina norte  "\najustado = entrada.strip()\nprint(ajustado)',
                },
            ],
        },
        {
            "titulo": "Mostrar Ficha no Console",
            "objetivo": "Exiba ficha_limpa usando print(...).",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 20,
            "sucesso": (
                "O registro apareceu limpo no painel e acendeu a recepção "
                "do posto comunitário! Energia atual: {energia}."
            ),
            "dicas": [
                "Escreva print(ficha_limpa) para mostrar o texto no terminal.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Recepção Iluminada",
                    "paragrafos": [
                        "Com os espaços removidos, o terminal precisa exibir a ficha para confirmar o cadastro.",
                        "ARIA diz: 'Chame print(ficha_limpa) para concluir a entrada.'",
                    ],
                },
                {
                    "titulo": "O que fazer",
                    "paragrafos": [
                        "Mantenha ficha_limpa e use print(ficha_limpa) para exibir na tela.",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'bruto = "  posto 01  "\nlimpo = bruto.strip()\nprint(limpo)',
                },
            ],
        },
    ],
}