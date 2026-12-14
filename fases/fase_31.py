# -*- coding: utf-8 -*-
"""Fase 31 — Fatiamento de textos com [inicio:fim]."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "codigo": "SZ-2026-ALFA"}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Extraia uma fatia do texto codigo (ex.: codigo[:2]) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "codigo": "SZ-2026-ALFA"}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Extraia o trecho final de codigo (ex.: codigo[-4:]) e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 31,
    "titulo": "Recorte de Pacote",
    "conceito_logica": "Fatiar strings com [inicio:fim]",
    "boas_vindas_aria": "Fase 31: vamos extrair partes específicas de um código usando fatiamento.",
    "missoes": [
        {
            "titulo": "Extrair prefixo com [:2]",
            "objetivo": "Use print(codigo[:2]) para exibir as duas primeiras letras de codigo.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O fatiamento texto[inicio:fim] recorta um trecho de uma string sem alterar o original."]},
                {"titulo": "História e contexto", "paragrafos": ["O identificador recebido é codigo = \"SZ-2026-ALFA\". Precisamos ler apenas o prefixo."]},
                {"titulo": "Exemplo neutro", "exemplo": 'tag = "BR-900"\nprint(tag[:2])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba os dois primeiros caracteres de codigo usando fatiamento e print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Prefixo extraído! Energia atual: {energia}.",
            "dicas": ["Use codigo[:2] dentro de print()."],
        },
        {
            "titulo": "Extrair sufixo com [-4:]",
            "objetivo": "Use print(codigo[-4:]) para exibir os quatro últimos caracteres de codigo.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Índices negativos no fatiamento (como [-4:]) pegam os últimos caracteres até o final da string."]},
                {"titulo": "História e contexto", "paragrafos": ["Agora leia o sufixo final da variável codigo."]},
                {"titulo": "Exemplo neutro", "exemplo": 'tag = "BR-900"\nprint(tag[-3:])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba os quatro últimos caracteres de codigo com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Sufixo extraído! Energia atual: {energia}.",
            "dicas": ["Use codigo[-4:] dentro de print()."],
        },
    ],
}