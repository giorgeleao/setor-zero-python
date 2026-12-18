# -*- coding: utf-8 -*-
"""Fase 381 — Formatar e unir etiquetas com .join() e compreensão."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "tags": ["net", "io", "ok"]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba ', '.join(t.upper() for t in tags) com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "tags": ["net", "io", "ok"]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba '|'.join(f'#{t}' for t in tags) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 381,
    "titulo": "Etiquetas em Linha",
    "conceito_logica": "Transformar e concatenar etiquetas com .join() em expressões geradoras",
    "boas_vindas_aria": "Fase 381: .join() com compreensão padroniza rótulos sem criar listas extras.",
    "missoes": [
        {
            "titulo": "Unir tags em maiúsculas separadas por ', '",
            "objetivo": "Use print(\", \".join(t.upper() for t in tags)) para exibir as etiquetas.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Passar t.upper() for t in tags para \", \".join() formata e une todas as etiquetas em uma única linha."]},
                {"titulo": "História e contexto", "paragrafos": ["Transforme tags = [\"net\", \"io\", \"ok\"] em maiúsculas separadas por ', '."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["a", "b"]\nprint(", ".join(x.upper() for x in xs))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba \", \".join(t.upper() for t in tags) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Etiquetas em maiúsculas exibidas! Energia atual: {energia}.",
            "dicas": ["Escreva print(\", \".join(t.upper() for t in tags))."],
        },
        {
            "titulo": "Prefixar tags com '#' e unir por '|'",
            "objetivo": "Use print(\"|\".join(f\"#{t}\" for t in tags)) para exibir a linha.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Formatar f\"#{t}\" dentro de \"|\".join() adiciona prefixo em cada item durante a junção."]},
                {"titulo": "História e contexto", "paragrafos": ["Monte a sequência de tags com '#' separada por '|'."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["a", "b"]\nprint("|".join(f"#{x}" for x in xs))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba \"|\".join(f\"#{t}\" for t in tags) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Etiquetas prefixadas exibidas! Energia atual: {energia}.",
            "dicas": ["Escreva print(\"|\".join(f\"#{t}\" for t in tags))."],
        },
    ],
}
