# -*- coding: utf-8 -*-
"""Fase 371 — Limpar e fatiar campos de telemetria com .strip() e .split(':')."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "registro": "  NODO08 : 94  "}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Divida e limpe com [p.strip() for p in registro.split(':')] e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "registro": "  NODO08 : 94  "}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba int(registro.split(':')[1].strip()) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 371,
    "titulo": "Telemetria Bruta",
    "conceito_logica": "Separar chave e valor em strings com .split(':') e .strip()",
    "boas_vindas_aria": "Fase 371: .split(':') + .strip() isola o identificador e o valor numérico da telemetria.",
    "missoes": [
        {
            "titulo": "Separar e limpar partes de registro com .split(':')",
            "objetivo": "Use print([p.strip() for p in registro.split(\":\")]) para exibir as partes.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Dividir por ':' com .split(\":\") e aplicar .strip() remove espaços sobrando de cada campo."]},
                {"titulo": "História e contexto", "paragrafos": ["Extraia as partes limpas de registro = \"  NODO08 : 94  \"."]},
                {"titulo": "Exemplo neutro", "exemplo": 's = " ID : 12 "\nprint([p.strip() for p in s.split(":")])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [p.strip() for p in registro.split(\":\")] usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Partes da telemetria limpas! Energia atual: {energia}.",
            "dicas": ["Escreva print([p.strip() for p in registro.split(\":\")])."],
        },
        {
            "titulo": "Converter o valor numérico da telemetria para inteiro",
            "objetivo": "Use print(int(registro.split(\":\")[1].strip())) para exibir o valor.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Indexar [1], limpar com .strip() e converter com int() permite operar o valor numericamente."]},
                {"titulo": "História e contexto", "paragrafos": ["Converta a leitura numérica de registro para int."]},
                {"titulo": "Exemplo neutro", "exemplo": 's = " ID : 12 "\nprint(int(s.split(":")[1].strip()))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba int(registro.split(\":\")[1].strip()) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Valor numérico convertido! Energia atual: {energia}.",
            "dicas": ["Escreva print(int(registro.split(\":\")[1].strip()))."],
        },
    ],
}
