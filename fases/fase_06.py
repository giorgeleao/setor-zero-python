# -*- coding: utf-8 -*-
"""Fase 06 - Decisões na Rede (if e else)."""
import ast


def _tem_if(arvore):
    return any(isinstance(no, ast.If) for no in ast.walk(arvore))


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_if(arvore):
        return "Usa a estrutura if para verificar se energia >= 100."
    if saida.strip() != "TURBINA LIGADA":
        return "Quando energia >= 100, exibe TURBINA LIGADA."
    return None


def _verificar_m2(arvore, saida, env, ini):
    for no in ast.walk(arvore):
        if isinstance(no, ast.If) and no.orelse:
            if saida.strip() != "MODO ECONOMIA":
                return "Como carga é 35 (menor que 50), o bloco else deve exibir MODO ECONOMIA."
            return None
    return "Usa if e else para tratar os dois caminhos possíveis."


FASE = {
    "numero": 6,
    "titulo": "Caminhos de Decisão",
    "boas_vindas_aria": "Chegou a hora de ensinar a cidade a tomar decisões sozinha usando if (se) e else (senão).",
    "missoes": [
        {
            "titulo": "Condição de Partida",
            "objetivo": 'Com energia = 120, usa if energia >= 100: para exibir "TURBINA LIGADA".',
            "secoes": [
                {
                    "titulo": "A estrutura if (se)",
                    "paragrafos": [
                        "if significa 'se'. O bloco recuado (indentado com 4 espaços) só roda quando a condição for verdadeira.",
                        "Não esqueças os dois-pontos (:) no final da linha do if.",
                    ],
                    "exemplo": 'nivel = 50\nif nivel >= 40:\n    print("AUTORIZADO")',
                }
            ],
            "inicial": lambda ctx: {"energia": 120},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: max(ctx_e := ini["energia"], 120) + 30,
            "sucesso": "Turbina acionada automaticamente! Energia atual: {energia}.",
            "dicas": [
                "Escreve if energia >= 100: com dois-pontos no final.",
                'Na linha seguinte, dá 4 espaços e escreve print("TURBINA LIGADA").',
                "Confere se o texto está todo em maiúsculas.",
            ],
        },
        {
            "titulo": "Plano Alternativo",
            "objetivo": 'Com carga = 35, se carga >= 50 exibe "MODO NORMAL", senão (else) exibe "MODO ECONOMIA".',
            "secoes": [
                {
                    "titulo": "A estrutura else (senão)",
                    "paragrafos": [
                        "else significa 'senão'. Ele roda quando a condição do if for falsa.",
                        "O else fica alinhado com o if e também termina com dois-pontos (:).",
                    ],
                    "exemplo": 'agua = 20\nif agua >= 50:\n    print("CHEIO")\nelse:\n    print("REPOR")',
                }
            ],
            "inicial": lambda ctx: {"energia": ctx["energia"], "carga": 35},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini["energia"] + 40,
            "sucesso": "Gestão inteligente ativada! Energia atual: {energia}.",
            "dicas": [
                'Começa com if carga >= 50: e dentro exibe "MODO NORMAL".',
                'Alinhado à esquerda, escreve else: e dentro exibe "MODO ECONOMIA".',
                "Verifica a indentação de 4 espaços dentro do if e do else.",
            ],
        },
    ],
}