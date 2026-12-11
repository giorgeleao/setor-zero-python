# -*- coding: utf-8 -*-
"""Fase 1: Primeiro Sinal no Terminal — Capítulo 1 da reconstrução."""
import ast


def _prints_validos(arvore):
    return [
        no
        for no in ast.walk(arvore)
        if isinstance(no, ast.Call) and isinstance(no.func, ast.Name) and no.func.id == "print"
    ]


def _verificar_m1(arvore, saida, env, ini):
    if len(_prints_validos(arvore)) < 1:
        return "Use o comando print(...) para transmitir o primeiro sinal de vida ao terminal."
    linhas = [linha.strip() for linha in saida.splitlines() if linha.strip()]
    if not linhas:
        return "Escreva uma mensagem entre aspas dentro de print(...) para que o farol responda."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if len(_prints_validos(arvore)) < 2:
        return "Envie pelo menos dois comandos print(...) em linhas separadas para confirmar os dois canais."
    linhas = [linha.strip() for linha in saida.splitlines() if linha.strip()]
    if len(linhas) < 2:
        return "O relatório da antena precisa ter pelo menos duas linhas na saída."
    return None


FASE = {
    "numero": 1,
    "titulo": "Primeiro Sinal no Terminal",
    "boas_vindas_aria": (
        "Capítulo 1 — O Blecaute: Após uma grande queda de energia, todo o Setor Zero "
        "mergulhou no silêncio. Apenas o terminal de emergência onde você está continua "
        "aceso. Vamos enviar o primeiro sinal para despertar os sistemas!"
    ),
    "regras_ast": [
        ["print(...)", "Permitido para transmitir mensagens na saída do terminal."],
        ["Texto livre", "Escreva suas próprias frases entre aspas com criatividade."],
        ["Sem exec/eval", "Validação segura pela árvore sintática (AST)."],
    ],
    "missoes": [
        {
            "titulo": "Acender o Farol Inicial",
            "objetivo": "Use print(...) para transmitir sua mensagem de ativação do Setor Zero.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 15,
            "sucesso": (
                "As lâmpadas de emergência dos Postes Norte piscaram e acenderam! "
                "A cidade ouviu seu chamado. Energia atual: {energia}."
            ),
            "dicas": [
                "Use print(...) com uma frase entre aspas dentro dos parênteses.",
                "Escreva a mensagem de despertar do seu jeito, desde que não fique vazia.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: Silêncio na Praça Central",
                    "paragrafos": [
                        "O vento sopra pelas ruas escuras do Setor Zero. Os painéis estão apagados e os postes não emitem luz há dias.",
                        "ARIA conecta seu console ao transmissor principal: 'Se enviarmos qualquer pulso de texto pelo comando print(), os relés dos Postes Norte vão despertar.'",
                    ],
                },
                {
                    "titulo": "O que fazer",
                    "paragrafos": [
                        "Escreva um comando print(...) com uma mensagem criada por você anunciando que o Setor Zero voltou.",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'print("Transmissor de emergência respondendo")',
                },
            ],
        },
        {
            "titulo": "Relatório de Duas Linhas",
            "objetivo": "Use dois comandos print(...) para enviar um boletim de duas linhas sobre a rede.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 20,
            "sucesso": (
                "Os sensores da praça responderam em sequência e a Arborização Central foi "
                "reativada! O Setor Zero começa a respirar de novo. Energia atual: {energia}."
            ),
            "dicas": [
                "Escreva dois comandos print(...), um em cada linha.",
                "Cada print(...) deve exibir uma frase diferente informando o estado da rede.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: O Eco nas Antenas",
                    "paragrafos": [
                        "Com os primeiros postes acesos, duas antenas de bairro pedem confirmação dupla antes de liberar a passagem de energia.",
                        "ARIA ajusta o receptor: 'Precisamos mandar dois avisos seguidos, um em cada linha, para sincronizar os dois canais.'",
                    ],
                },
                {
                    "titulo": "O que fazer",
                    "paragrafos": [
                        "Use dois comandos print(...) em linhas separadas para enviar seu relatório de duas etapas.",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'print("Canal 1: sinal estabilizado")\nprint("Canal 2: pronto para carga")',
                },
            ],
        },
    ],
}