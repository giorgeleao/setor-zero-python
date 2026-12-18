# -*- coding: utf-8 -*-
"""Fase 261 — Separar campos delimitados por caractere com str.split(sep)."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "registro": "R06;Norte;85"}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Divida registro com registro.split(';') e exiba a lista com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "registro": "R06;Norte;85"}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Extraia o campo de valor com int(registro.split(';')[2]) e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 261,
    "titulo": "Campos Delimitados",
    "conceito_logica": "Fatiar registros CSV/ponto-e-vírgula com split(';') e converter tipos",
    "boas_vindas_aria": "Fase 261: passar ';' para split() separa cada coluna de um registro estruturado.",
    "missoes": [
        {
            "titulo": "Separar registro em campos com registro.split(';')",
            "objetivo": "Use print(registro.split(\";\")) para exibir a lista de campos.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Informar \";\" em .split(\";\") divide o texto exatamente onde há ponto-e-vírgula."]},
                {"titulo": "História e contexto", "paragrafos": ["Separe registro = \"R06;Norte;85\" em seus campos individuais."]},
                {"titulo": "Exemplo neutro", "exemplo": 'linha = "A1;Sul;40"\nprint(linha.split(";"))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba registro.split(\";\") usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Campos separados com split(';')! Energia atual: {energia}.",
            "dicas": ["Escreva print(registro.split(\";\"))."],
        },
        {
            "titulo": "Converter o terceiro campo para inteiro com int(registro.split(';')[2])",
            "objetivo": "Use print(int(registro.split(\";\")[2])) para exibir o valor numérico.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Após separar em lista, o índice [2] acessa o terceiro campo e int() o converte para número."]},
                {"titulo": "História e contexto", "paragrafos": ["Extraia o valor numérico do terceiro campo de registro."]},
                {"titulo": "Exemplo neutro", "exemplo": 'linha = "A1;Sul;40"\nprint(int(linha.split(";")[2]))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba int(registro.split(\";\")[2]) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Campo numérico extraído e convertido! Energia atual: {energia}.",
            "dicas": ["Escreva print(int(registro.split(\";\")[2]))."],
        },
    ],
}
