# -*- coding: utf-8 -*-
"""Fase 361 — Normalizar separadores de código com .replace()."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "codigo": "NODO_08_A"}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Substitua '_' por '-' com codigo.replace('_', '-') e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "codigo": "NODO_08_A"}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba codigo.replace('_', '-').lower() com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 361,
    "titulo": "Separador Padrão",
    "conceito_logica": "Padronizar delimitadores de texto com .replace() e encadear .lower()",
    "boas_vindas_aria": "Fase 361: .replace('_', '-') unifica identificadores antes de gravar no log.",
    "missoes": [
        {
            "titulo": "Trocar '_' por '-' em codigo com .replace()",
            "objetivo": "Use print(codigo.replace(\"_\", \"-\")) para exibir o código normalizado.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O método .replace(\"_\", \"-\") substitui todos os sublinhados por hífen sem alterar a string original."]},
                {"titulo": "História e contexto", "paragrafos": ["Padronize codigo = \"NODO_08_A\" trocando '_' por '-'."]},
                {"titulo": "Exemplo neutro", "exemplo": 's = "A_B_C"\nprint(s.replace("_", "-"))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba codigo.replace(\"_\", \"-\") usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Separador normalizado! Energia atual: {energia}.",
            "dicas": ["Escreva print(codigo.replace(\"_\", \"-\"))."],
        },
        {
            "titulo": "Normalizar separador e converter para minúsculas",
            "objetivo": "Use print(codigo.replace(\"_\", \"-\").lower()) para exibir o resultado.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Encadear .replace() e .lower() aplica duas transformações em sequência."]},
                {"titulo": "História e contexto", "paragrafos": ["Converta o código normalizado para minúsculas."]},
                {"titulo": "Exemplo neutro", "exemplo": 's = "A_B_C"\nprint(s.replace("_", "-").lower())'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba codigo.replace(\"_\", \"-\").lower() usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Código em minúsculas exibido! Energia atual: {energia}.",
            "dicas": ["Escreva print(codigo.replace(\"_\", \"-\").lower())."],
        },
    ],
}
