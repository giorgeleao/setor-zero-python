# -*- coding: utf-8 -*-
"""Fase 256 — Limpar espaços nas bordas de textos com .strip()."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "bruto": "  SETOR_06  \n"}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Limpe bruto com bruto.strip() e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "entradas": [" alfa ", "BETA\n", "  gama"],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Normalize cada item com [e.strip().upper() for e in entradas] e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 256,
    "titulo": "Limpeza de Borda",
    "conceito_logica": "Remover espaços e quebras de linha com .strip() em textos e listas",
    "boas_vindas_aria": "Fase 256: .strip() remove espaços e quebras nas extremidades antes de comparar ou salvar.",
    "missoes": [
        {
            "titulo": "Remover espaços e quebras de bruto com bruto.strip()",
            "objetivo": "Use print(bruto.strip()) para exibir o texto limpo.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O método .strip() remove espaços em branco, tabulações e quebras de linha no início e no fim."]},
                {"titulo": "História e contexto", "paragrafos": ["Limpe bruto = \"  SETOR_06  \\n\" antes de registrar."]},
                {"titulo": "Exemplo neutro", "exemplo": 's = "  OK  \\n"\nprint(s.strip())'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba bruto.strip() usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Texto limpo com .strip()! Energia atual: {energia}.",
            "dicas": ["Escreva print(bruto.strip())."],
        },
        {
            "titulo": "Limpar e converter entradas para maiúsculas com compreensão",
            "objetivo": "Use print([e.strip().upper() for e in entradas]) para exibir a lista normalizada.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Encadear .strip().upper() dentro de uma compreensão padroniza toda a lista de entradas."]},
                {"titulo": "História e contexto", "paragrafos": ["Padronize entradas removendo bordas e convertendo para maiúsculas."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = [" um ", "DOIS\\n"]\nprint([x.strip().upper() for x in xs])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [e.strip().upper() for e in entradas] usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Lista de entradas normalizada! Energia atual: {energia}.",
            "dicas": ["Escreva print([e.strip().upper() for e in entradas])."],
        },
    ],
}
