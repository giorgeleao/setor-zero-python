# -*- coding: utf-8 -*-
"""Fase 376 — Numerar linhas com zeros à esquerda usando enumerate() e .zfill()."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "canais": ["CHK", "SYNC", "END"]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba [f'{str(i).zfill(2)}-{c}' for i, c in enumerate(canais, start=1)] com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "canais": ["CHK", "SYNC", "END"]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Una com ' / ' usando ' / '.join([f'{str(i).zfill(2)}-{c}' for i, c in enumerate(canais, start=1)]) e print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 376,
    "titulo": "Trilha Numerada",
    "conceito_logica": "Combinar enumerate(..., start=1), .zfill(2) e .join() para rótulos limpos",
    "boas_vindas_aria": "Fase 376: str(i).zfill(2) mantém a numeração alinhada em 01, 02, 03...",
    "missoes": [
        {
            "titulo": "Gerar rótulos '01-CHK' com enumerate() e .zfill(2)",
            "objetivo": "Use print([f\"{str(i).zfill(2)}-{c}\" for i, c in enumerate(canais, start=1)]) para exibir os rótulos.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Combinar enumerate(..., start=1) com str(i).zfill(2) formata índices de dois dígitos."]},
                {"titulo": "História e contexto", "paragrafos": ["Numere canais = [\"CHK\", \"SYNC\", \"END\"] com dois dígitos."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["A", "B"]\nprint([f"{str(i).zfill(2)}-{x}" for i, x in enumerate(xs, start=1)])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba a lista de rótulos formatados usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Rótulos numerados gerados! Energia atual: {energia}.",
            "dicas": ["Escreva print([f\"{str(i).zfill(2)}-{c}\" for i, c in enumerate(canais, start=1)])."],
        },
        {
            "titulo": "Unir os rótulos numerados com ' / ' usando .join()",
            "objetivo": "Use print(\" / \".join(f\"{str(i).zfill(2)}-{c}\" for i, c in enumerate(canais, start=1))) para exibir a linha.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Passar a expressão geradora para \" / \".join(...) cria uma faixa única de status."]},
                {"titulo": "História e contexto", "paragrafos": ["Junte os rótulos dos canais separados por ' / '."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["A", "B"]\nprint(" / ".join(f"{str(i).zfill(2)}-{x}" for i, x in enumerate(xs, start=1)))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba a faixa unida por ' / ' usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Faixa de rótulos exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(\" / \".join(f\"{str(i).zfill(2)}-{c}\" for i, c in enumerate(canais, start=1)))."],
        },
    ],
}
