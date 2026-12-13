# -*- coding: utf-8 -*-
"""Fase 57 — Cidade 02: Malha Conectada | Conceito: ramificação alternativa com else."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_if_else = any(isinstance(no, ast.If) and len(no.orelse) > 0 for no in ast.walk(arvore))
    modo = env.get("modo")
    if tem_if_else and isinstance(modo, str) and len(modo.strip()) > 0:
        return None
    if not tem_if_else:
        return "Use if e else para cobrir os dois caminhos possíveis da decisão."
    return "Defina a variável modo (com texto) no caminho que for executado."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 57,
    "titulo": "Dois Caminhos com if / else",
    "conceito_logica": "Decisão alternativa com else",
    "boas_vindas_aria": "Na Fase 57 você usa else para definir o que acontece quando a condição do if é falsa.",
    "missoes": [
        {
            "titulo": "Configurar modo com if e else",
            "objetivo": "Use if e else e defina a variável modo como texto.",
            "secoes": [
                {
                    "titulo": "Novo conceito: else",
                    "paragrafos": [
                        "O bloco else roda quando a condição do if não é atendida.",
                        "Assim, todo cenário tem uma resposta definida.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Escreva uma estrutura if ... else ... que atribua um texto a modo.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estrutura", "É obrigatório ter if e else."],
                ["Variável", "modo deve receber um texto (string)."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Caminho alternativo configurado! Energia atual: {energia}.",
            "dicas": [
                "Crie uma variável de teste, como bateria = 30.",
                "Use if bateria >= 50: ... else: ...",
                'Em um dos blocos, escreva modo = "reserva".',
            ],
        }
    ],
}