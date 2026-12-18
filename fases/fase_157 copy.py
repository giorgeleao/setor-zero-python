# -*- coding: utf-8 -*-
"""Fase 157 — Substituir trechos e converter textos para maiúsculas."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "codigo": "setor_04_ativo"}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Substitua '_' por '-' com .replace('_', '-') e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "etiquetas": ["norte", "sul", "leste"],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Converta cada item de etiquetas para maiúsculas com .upper() e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 157,
    "titulo": "Formatação de Rótulos",
    "conceito_logica": "Transformar strings com .replace() e .upper() em listas",
    "boas_vindas_aria": "Fase 157: .replace() ajusta separadores e .upper() padroniza rótulos em maiúsculas.",
    "missoes": [
        {
            "titulo": "Trocar '_' por '-' em codigo usando .replace()",
            "objetivo": "Use print(codigo.replace(\"_\", \"-\")) para exibir o código ajustado.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O método texto.replace(antigo, novo) retorna uma nova string com as ocorrências substituídas."]},
                {"titulo": "História e contexto", "paragrafos": ["Ajuste codigo = \"setor_04_ativo\" trocando \"_\" por \"-\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'rot = "linha_1_ok"\nprint(rot.replace("_", "-"))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba codigo.replace(\"_\", \"-\") usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Separador ajustado com .replace()! Energia atual: {energia}.",
            "dicas": ["Escreva print(codigo.replace(\"_\", \"-\"))."],
        },
        {
            "titulo": "Converter etiquetas para maiúsculas com .upper()",
            "objetivo": "Use [e.upper() for e in etiquetas] e exiba a lista com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Chamar .upper() em cada string de uma list comprehension padroniza rótulos em maiúsculas."]},
                {"titulo": "História e contexto", "paragrafos": ["Converta etiquetas = [\"norte\", \"sul\", \"leste\"] para maiúsculas."]},
                {"titulo": "Exemplo neutro", "exemplo": 'nomes = ["a", "b"]\nprint([n.upper() for n in nomes])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [e.upper() for e in etiquetas] com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Rótulos em maiúsculas exibidos! Energia atual: {energia}.",
            "dicas": ["Use [e.upper() for e in etiquetas] dentro de print()."],
        },
    ],
}
