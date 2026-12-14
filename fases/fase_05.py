# -*- coding: utf-8 -*-
"""Fase 5: Medidor da Barragem — Converter texto em inteiro com int()."""
import ast


def _tem_chamada(arvore, nome_func):
    return any(
        isinstance(no, ast.Call)
        and isinstance(no.func, ast.Name)
        and no.func.id == nome_func
        for no in ast.walk(arvore)
    )


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_chamada(arvore, "int"):
        return "Use int(...) para converter um texto numérico em número inteiro."
    val = env.get("leitura_inteira")
    if not isinstance(val, int) or isinstance(val, bool):
        return "Guarde o número inteiro convertido na variável leitura_inteira."
    return None


def _verificar_m2(arvore, saida, env, ini):
    val = env.get("leitura_inteira")
    if not isinstance(val, int) or isinstance(val, bool):
        return "Defina leitura_inteira usando int(...) antes de imprimir."
    linhas = [linha.strip() for linha in saida.splitlines() if linha.strip()]
    if not _tem_chamada(arvore, "print") or not linhas:
        return "Use print(leitura_inteira) para mostrar o valor convertido na tela."
    return None


FASE = {
    "numero": 5,
    "titulo": "Medidor da Barragem",
    "boas_vindas_aria": (
        "Capítulo 1 — O Blecaute: O medidor da barragem envia o nível da água como "
        "texto entre aspas. Vamos usar int() para transformar esse texto em número inteiro."
    ),
    "regras_ast": [
        ["int(...)", "Converte um texto com dígitos (como \"80\") em número inteiro (80)."],
        ["print(...)", "Exibe o número convertido no terminal."],
        ["Sem exec/eval", "Validação segura pela árvore sintática (AST)."],
    ],
    "missoes": [
        {
            "titulo": "Converter Leitura Textual",
            "objetivo": "Use int(...) para converter um texto numérico e guarde em leitura_inteira.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 15,
            "sucesso": (
                "A leitura da barragem virou número real e abriu a comporta de água "
                "para a fonte da praça! Energia atual: {energia}."
            ),
            "dicas": [
                'Passe um texto com números dentro de int(...), como int("80").',
                "Salve o resultado em leitura_inteira.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: Números Presos em Aspas",
                    "paragrafos": [
                        "A bomba hidráulica da barragem lê o nível do reservatório, mas envia o valor como texto.",
                        "ARIA explica: 'Enquanto estiver como texto, o sistema não pode tratar como número. O comando int() faz essa conversão.'",
                    ],
                },
                {
                    "titulo": "O que fazer",
                    "paragrafos": [
                        "Converta um texto numérico usando int(...) e guarde na variável leitura_inteira.",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'pressao_txt = "30"\npressao_num = int(pressao_txt)\nprint(pressao_num)',
                },
            ],
        },
        {
            "titulo": "Confirmar Valor no Painel",
            "objetivo": "Exiba leitura_inteira na tela usando print(...).",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 20,
            "sucesso": (
                "A água voltou a circular pelos canais do Setor Zero e reanimou "
                "os jardins da praça! Energia atual: {energia}."
            ),
            "dicas": [
                "Chame print(leitura_inteira) para exibir o número convertido.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Fluxo Liberado",
                    "paragrafos": [
                        "Com a conversão feita, a válvula da barragem aguarda o sinal na tela para abrir o fluxo.",
                        "ARIA diz: 'Mostre leitura_inteira no console para confirmar a abertura.'",
                    ],
                },
                {
                    "titulo": "O que fazer",
                    "paragrafos": [
                        "Mantenha leitura_inteira e exiba o valor com print(leitura_inteira).",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'taxa_txt = "14"\ntaxa = int(taxa_txt)\nprint(taxa)',
                },
            ],
        },
    ],
}