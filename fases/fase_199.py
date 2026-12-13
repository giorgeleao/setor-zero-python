# -*- coding: utf-8 -*-
"""Fase 199 — Cidade 04 | Conceito: variável booleana com not para confirmar ausência de falha."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_not = any(isinstance(no, ast.UnaryOp) and isinstance(no.op, ast.Not) for no in ast.walk(arvore))
    ok = env.get("sem_falha_setor6")
    if tem_not and isinstance(ok, bool) and ok is True:
        return None
    if not tem_not:
        return "Use o operador not para definir sem_falha_setor6."
    return "A variável sem_falha_setor6 deve ser True."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 199,
    "titulo": "Confirmação Sem Falha com not",
    "conceito_logica": "Uso de not sobre variável booleana para confirmar ausência de falha",
    "boas_vindas_aria": "Na Fase 199 você usa not para confirmar sem_falha_setor6 antes de fechar a Cidade 04.",
    "missoes": [
        {
            "titulo": "Definir sem_falha_setor6 = True usando not",
            "objetivo": "Use not no código e deixe sem_falha_setor6 = True.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Negar variável de falha",
                    "paragrafos": [
                        "Se falha_ativa vale False, então not falha_ativa avalia como True.",
                        "Isso deixa claro no código que o sistema está livre de falhas.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Defina falha_ativa = False e use not para definir sem_falha_setor6 = True.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Operador", "Use not."],
                ["Resultado", "sem_falha_setor6 deve ser True."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Ausência de falha confirmada! Energia atual: {energia}.",
            "dicas": [
                "Comece com falha_ativa = False.",
                "Escreva sem_falha_setor6 = not falha_ativa.",
                "not False resulta em True.",
            ],
        }
    ],
}