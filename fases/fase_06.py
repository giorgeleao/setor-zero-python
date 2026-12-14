# -*- coding: utf-8 -*-
"""Fase 6: Etiquetas do Depósito — Converter número em texto com str()."""
import ast


def _tem_chamada(arvore, nome_func):
    return any(
        isinstance(no, ast.Call)
        and isinstance(no.func, ast.Name)
        and no.func.id == nome_func
        for no in ast.walk(arvore)
    )


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_chamada(arvore, "str"):
        return "Use str(...) para transformar um número em texto."
    etiqueta = env.get("etiqueta_lote")
    if not isinstance(etiqueta, str) or not etiqueta:
        return "Guarde o texto gerado por str(...) na variável etiqueta_lote."
    return None


def _verificar_m2(arvore, saida, env, ini):
    etiqueta = env.get("etiqueta_lote")
    if not isinstance(etiqueta, str) or not etiqueta:
        return "Crie etiqueta_lote usando str(...) antes de imprimir."
    linhas = [linha.strip() for linha in saida.splitlines() if linha.strip()]
    if not _tem_chamada(arvore, "print") or not linhas:
        return "Use print(etiqueta_lote) para exibir a etiqueta no terminal."
    return None


FASE = {
    "numero": 6,
    "titulo": "Etiquetas do Depósito",
    "boas_vindas_aria": (
        "Capítulo 1 — O Blecaute: Os jardins já têm água e luz. Agora os drones "
        "do depósito precisam gerar etiquetas em formato de texto com str()."
    ),
    "regras_ast": [
        ["str(...)", "Converte um número (como 108) em texto (\"108\")."],
        ["print(...)", "Imprime a etiqueta na tela do terminal."],
        ["Sem exec/eval", "Validação segura pela árvore sintática (AST)."],
    ],
    "missoes": [
        {
            "titulo": "Gerar Código em Texto",
            "objetivo": "Use str(...) sobre um número e salve na variável etiqueta_lote.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 15,
            "sucesso": (
                "As etiquetas do depósito saíram legíveis e organizaram os primeiros "
                "contêineres de suprimentos! Energia atual: {energia}."
            ),
            "dicas": [
                "Chame str(numero) e guarde o resultado em etiqueta_lote.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: Caixas no Galpão",
                    "paragrafos": [
                        "Os primeiros caixotes de suprimentos chegaram ao galpão do Setor Zero, mas o sistema de etiquetas só aceita texto.",
                        "ARIA avisa: 'Quando um número precisa virar texto, usamos str() para fazer a ponte.'",
                    ],
                },
                {
                    "titulo": "O que fazer",
                    "paragrafos": [
                        "Use str(...) em um número e guarde o resultado em etiqueta_lote.",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": "codigo_num = 27\ncodigo_txt = str(codigo_num)\nprint(codigo_txt)",
                },
            ],
        },
        {
            "titulo": "Imprimir Etiqueta no Console",
            "objetivo": "Exiba etiqueta_lote usando print(...).",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 20,
            "sucesso": (
                "O leitor ótico confirmou a etiqueta e ativou a esteira principal "
                "do depósito! Energia atual: {energia}."
            ),
            "dicas": [
                "Escreva print(etiqueta_lote) na saída.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Esteira em Movimento",
                    "paragrafos": [
                        "A esteira do armazém só avança depois que a etiqueta aparece no monitor de conferência.",
                        "ARIA diz: 'Mostre etiqueta_lote na tela para validar o registro.'",
                    ],
                },
                {
                    "titulo": "O que fazer",
                    "paragrafos": [
                        "Mantenha etiqueta_lote e chame print(etiqueta_lote) para exibi-la.",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": "serie = 504\ntexto_serie = str(serie)\nprint(texto_serie)",
                },
            ],
        },
    ],
}