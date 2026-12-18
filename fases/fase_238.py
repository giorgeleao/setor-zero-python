# -*- coding: utf-8 -*-
"""Fase 238 — Formatar itens numerados com enumerate() e f-strings."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "etapas": ["Coletar", "Validar", "Enviar"]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Crie [f'{i}. {e}' for i, e in enumerate(etapas, start=1)] e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "etapas": ["Coletar", "Validar", "Enviar"]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Una os itens numerados com ' | ' usando ' | '.join(...) e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 238,
    "titulo": "Etapas Numeradas",
    "conceito_logica": "Combinar enumerate(..., start=1) com f-strings e join() para formatar sequências",
    "boas_vindas_aria": "Fase 238: numerar etapas com enumerate(..., start=1) cria uma sequência legível para exibição.",
    "missoes": [
        {
            "titulo": "Formatar etapas como '1. Coletar' com enumerate(etapas, start=1)",
            "objetivo": "Use print([f\"{i}. {e}\" for i, e in enumerate(etapas, start=1)]) para exibir a lista.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Usar f\"{i}. {e}\" dentro da compreensão com enumerate(etapas, start=1) numera cada etapa a partir de 1."]},
                {"titulo": "História e contexto", "paragrafos": ["Formate etapas = [\"Coletar\", \"Validar\", \"Enviar\"] com numeração iniciando em 1."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["Ler", "Gravar"]\nprint([f"{n}. {item}" for n, item in enumerate(xs, start=1)])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [f\"{i}. {e}\" for i, e in enumerate(etapas, start=1)] usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Etapas numeradas formatadas! Energia atual: {energia}.",
            "dicas": ["Escreva print([f\"{i}. {e}\" for i, e in enumerate(etapas, start=1)])."],
        },
        {
            "titulo": "Unir etapas numeradas com ' | ' usando .join()",
            "objetivo": "Use print(\" | \".join(f\"{i}. {e}\" for i, e in enumerate(etapas, start=1))) para exibir a linha.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Passar a expressão geradora diretamente para \" | \".join(...) une as etapas formatadas em uma única linha."]},
                {"titulo": "História e contexto", "paragrafos": ["Junte as etapas numeradas separando cada uma por \" | \"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["Ler", "Gravar"]\nprint(" | ".join(f"{n}. {item}" for n, item in enumerate(xs, start=1)))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba \" | \".join(f\"{i}. {e}\" for i, e in enumerate(etapas, start=1)) com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Linha de etapas unida com sucesso! Energia atual: {energia}.",
            "dicas": ["Escreva print(\" | \".join(f\"{i}. {e}\" for i, e in enumerate(etapas, start=1)))."],
        },
    ],
}
