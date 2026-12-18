# -*- coding: utf-8 -*-
"""Fase 241 — Substituir separadores em textos com str.replace()."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "codigo": "SET_05_ROTA_A"}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Substitua '_' por '-' em codigo com codigo.replace('_', '-') e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "codigo": "SET_05_ROTA_A"}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Normalize codigo para minúsculas e troque '_' por '-' em uma expressão e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 241,
    "titulo": "Troca de Separador",
    "conceito_logica": "Padronizar identificadores textuais substituindo caracteres com .replace()",
    "boas_vindas_aria": "Fase 241: .replace(antigo, novo) padroniza separadores sem alterar a string original.",
    "missoes": [
        {
            "titulo": "Trocar '_' por '-' em codigo com codigo.replace('_', '-')",
            "objetivo": "Use print(codigo.replace(\"_\", \"-\")) para exibir o código formatado.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O método .replace(\"_\", \"-\") cria uma nova string trocando cada underline por hífen."]},
                {"titulo": "História e contexto", "paragrafos": ["Padronize codigo = \"SET_05_ROTA_A\" trocando \"_\" por \"-\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'tag = "MOD_01_OK"\nprint(tag.replace("_", "-"))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba codigo.replace(\"_\", \"-\") usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Separador substituído com .replace()! Energia atual: {energia}.",
            "dicas": ["Escreva print(codigo.replace(\"_\", \"-\"))."],
        },
        {
            "titulo": "Converter codigo para minúsculas e trocar '_' por '-'",
            "objetivo": "Use print(codigo.lower().replace(\"_\", \"-\")) para exibir o identificador normalizado.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Encadear .lower().replace(\"_\", \"-\") aplica ambas as transformações em sequência."]},
                {"titulo": "História e contexto", "paragrafos": ["Gere a versão em minúsculas de codigo com \"_\" substituído por \"-\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'tag = "MOD_01_OK"\nprint(tag.lower().replace("_", "-"))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba codigo.lower().replace(\"_\", \"-\") usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Identificador normalizado em minúsculas e com hífen! Energia atual: {energia}.",
            "dicas": ["Escreva print(codigo.lower().replace(\"_\", \"-\"))."],
        },
    ],
}
