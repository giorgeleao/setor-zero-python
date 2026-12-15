# -*- coding: utf-8 -*-
"""Fase 141 — Padronizar entradas de texto com .strip() e .lower()."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "comando": "  ATIVAR_REDE  "}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Normalize comando com .strip().lower() e exiba o resultado com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "entradas": ["  Norte ", "SUL\n", "  leste  "],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Normalize cada item de entradas com item.strip().lower() e exiba a lista com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 141,
    "titulo": "Normalizador de Texto",
    "conceito_logica": "Remover espaços extras e padronizar caixa com .strip() e .lower()",
    "boas_vindas_aria": "Fase 141: limpar espaços e padronizar maiúsculas/minúsculas evita falhas em comparações de texto.",
    "missoes": [
        {
            "titulo": "Limpar e converter comando para minúsculas",
            "objetivo": "Use print(comando.strip().lower()) para exibir o comando normalizado.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Encadear .strip().lower() remove espaços nas bordas e deixa todas as letras minúsculas."]},
                {"titulo": "História e contexto", "paragrafos": ["A variável comando veio com espaços em branco: \"  ATIVAR_REDE  \"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'txt = "  MODO_ECO  "\nprint(txt.strip().lower())'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba comando.strip().lower() usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Comando normalizado com sucesso! Energia atual: {energia}.",
            "dicas": ["Escreva print(comando.strip().lower())."],
        },
        {
            "titulo": "Padronizar todas as strings de entradas",
            "objetivo": "Use [e.strip().lower() for e in entradas] e exiba a lista com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar .strip().lower() em uma list comprehension padroniza várias entradas de uma só vez."]},
                {"titulo": "História e contexto", "paragrafos": ["Padronize cada texto de entradas = [\"  Norte \", \"SUL\\n\", \"  leste  \"]."]},
                {"titulo": "Exemplo neutro", "exemplo": 'lista = ["  A ", "B  "]\nprint([x.strip().lower() for x in lista])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Normalize cada item de entradas com .strip().lower() e exiba com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Lista de entradas padronizada! Energia atual: {energia}.",
            "dicas": ["Use [e.strip().lower() for e in entradas] dentro de print()."],
        },
    ],
}