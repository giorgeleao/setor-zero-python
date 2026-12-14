# -*- coding: utf-8 -*-
"""Fase 8: Telão da Praça — Montar mensagens com f-string no Setor Zero."""
import ast


def _tem_fstring(arvore):
    return any(isinstance(no, ast.JoinedStr) for no in ast.walk(arvore))


def _tem_print(arvore):
    return any(
        isinstance(no, ast.Call)
        and isinstance(no.func, ast.Name)
        and no.func.id == "print"
        for no in ast.walk(arvore)
    )


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_fstring(arvore):
        return 'Use uma f-string (f"...{variavel}...") para montar aviso_praca.'
    aviso = env.get("aviso_praca")
    if not isinstance(aviso, str) or not aviso.strip():
        return "Guarde o texto montado com f-string na variável aviso_praca."
    return None


def _verificar_m2(arvore, saida, env, ini):
    aviso = env.get("aviso_praca")
    if not isinstance(aviso, str) or not aviso.strip():
        return "Crie aviso_praca usando uma f-string antes de imprimir."
    linhas = [linha.strip() for linha in saida.splitlines() if linha.strip()]
    if not _tem_print(arvore) or not linhas:
        return "Use print(aviso_praca) para mostrar a mensagem no telão."
    return None


FASE = {
    "numero": 8,
    "titulo": "Telão da Praça",
    "boas_vindas_aria": (
        "Capítulo 1 — O Blecaute: O almoxarifado foi aberto e moradores começam a "
        "circular. Vamos programar o telão da praça usando f-string!"
    ),
    "regras_ast": [
        ["f-string", 'Permite encaixar variáveis dentro de chaves {} em textos com f"...".'],
        ["print(...)", "Exibe o aviso final no console."],
        ["Sem exec/eval", "Validação segura pela árvore sintática (AST)."],
    ],
    "missoes": [
        {
            "titulo": "Compor Aviso Dinâmico",
            "objetivo": 'Use uma f-string (f"...{variavel}...") e guarde em aviso_praca.',
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 15,
            "sucesso": (
                "A mensagem dinâmica apareceu no telão e iluminou o coreto "
                "da praça! Energia atual: {energia}."
            ),
            "dicas": [
                'Coloque a letra f antes das aspas e use {nome_da_variavel} dentro do texto.',
                "Guarde o resultado em aviso_praca.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: O Coreto Iluminado",
                    "paragrafos": [
                        "Os primeiros cidadãos se reúnem perto do coreto e olham para o telão principal da praça.",
                        "ARIA explica: 'Com uma f-string, você junta texto fixo e o valor de uma variável de forma simples.'",
                    ],
                },
                {
                    "titulo": "O que fazer",
                    "paragrafos": [
                        "Crie uma variável, monte um texto com f-string incluindo ela entre {} e salve em aviso_praca.",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'bairro = "Vila Norte"\nrecado = f"Base ativa em {bairro}"\nprint(recado)',
                },
            ],
        },
        {
            "titulo": "Transmitir no Telão",
            "objetivo": "Exiba aviso_praca na tela usando print(...).",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 20,
            "sucesso": (
                "O telão da praça transmitiu o aviso com clareza e reativou "
                "os bancos iluminados ao redor! Energia atual: {energia}."
            ),
            "dicas": [
                "Escreva print(aviso_praca) para exibir a mensagem montada.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Voz da Praça",
                    "paragrafos": [
                        "O texto está pronto na memória; agora falta enviá-lo para o painel principal da praça.",
                        "ARIA diz: 'Chame print(aviso_praca) para o telão exibir a frase completa.'",
                    ],
                },
                {
                    "titulo": "O que fazer",
                    "paragrafos": [
                        "Mantenha aviso_praca e use print(aviso_praca) para mostrar na saída.",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'turno = "manhã"\nfrase = f"Equipe em alerta no turno da {turno}"\nprint(frase)',
                },
            ],
        },
    ],
}