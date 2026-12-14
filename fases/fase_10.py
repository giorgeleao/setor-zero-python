# -*- coding: utf-8 -*-
"""Fase 10: Rádio da Patrulha — Minúsculas com .lower() no Setor Zero."""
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
    if not _tem_metodo(arvore, "lower"):
        return "Chame .lower() em um texto para convertê-lo em letras minúsculas."
    cmd = env.get("comando_radio")
    if not isinstance(cmd, str) or not cmd.strip() or cmd != cmd.lower():
        return "Guarde o texto em minúsculas na variável comando_radio."
    return None


def _verificar_m2(arvore, saida, env, ini):
    cmd = env.get("comando_radio")
    if not isinstance(cmd, str) or not cmd.strip() or cmd != cmd.lower():
        return "Defina comando_radio usando .lower() antes de imprimir."
    linhas = [linha.strip() for linha in saida.splitlines() if linha.strip()]
    if not _tem_print(arvore) or not linhas:
        return "Use print(comando_radio) para exibir o comando normalizado na tela."
    return None


FASE = {
    "numero": 10,
    "titulo": "Rádio da Patrulha",
    "boas_vindas_aria": (
        "Capítulo 1 — O Blecaute: As avenidas já têm placas claras. Agora o rádio "
        "de comunicação recebe comandos misturados e precisa normalizar tudo com .lower()."
    ),
    "regras_ast": [
        [".lower()", "Transforma as letras de um texto em minúsculas."],
        ["print(...)", "Mostra o comando normalizado no terminal."],
        ["Sem exec/eval", "Validação segura pela árvore sintática (AST)."],
    ],
    "missoes": [
        {
            "titulo": "Normalizar Comando de Rádio",
            "objetivo": "Use .lower() em um texto e salve em comando_radio.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 15,
            "sucesso": (
                "O rádio decodificou o comando sem ruído e ligou a torre "
                "de comunicação local! Energia atual: {energia}."
            ),
            "dicas": [
                "Chame .lower() sobre um texto ou variável e guarde em comando_radio.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: Frequência do Setor",
                    "paragrafos": [
                        "As equipes de apoio enviam mensagens pelo rádio em caixa alta ou misturada, mas o decodificador interno exige tudo em minúsculas.",
                        "ARIA ajusta o canal: 'O método .lower() converte as letras para minúsculas de um jeito rápido.'",
                    ],
                },
                {
                    "titulo": "O que fazer",
                    "paragrafos": [
                        "Use .lower() em um texto ou variável e guarde o resultado em comando_radio.",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'mensagem = "RETORNO BASE"\nlimpa = mensagem.lower()\nprint(limpa)',
                },
            ],
        },
        {
            "titulo": "Confirmar Transmissão no Console",
            "objetivo": "Exiba comando_radio na tela usando print(...).",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 20,
            "sucesso": (
                "O sinal do rádio ecoou limpo no console e concluiu a primeira "
                "etapa de comunicação do Setor Zero! Energia atual: {energia}."
            ),
            "dicas": [
                "Escreva print(comando_radio) para exibir o resultado.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Eco Sincronizado",
                    "paragrafos": [
                        "Com o comando normalizado, o console precisa mostrar o texto para confirmar o envio.",
                        "ARIA diz: 'Chame print(comando_radio) para encerrar o ciclo do rádio.'",
                    ],
                },
                {
                    "titulo": "O que fazer",
                    "paragrafos": [
                        "Mantenha comando_radio e chame print(comando_radio) para mostrar na tela.",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'sinal = "CHECK OK"\nnormal = sinal.lower()\nprint(normal)',
                },
            ],
        },
    ],
}