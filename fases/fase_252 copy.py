# -*- coding: utf-8 -*-
"""Fase 252 — Cidade 06 | Conceito: atualização incremental com += na Cidade 06."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_aug_add = any(
        isinstance(no, ast.AugAssign)
        and isinstance(no.op, ast.Add)
        and isinstance(no.target, ast.Name)
        and no.target.id == "carga_setor6"
        for no in ast.walk(arvore)
    )
    val = env.get("carga_setor6")
    if tem_aug_add and isinstance(val, (int, float)) and not isinstance(val, bool) and val >= 20:
        return None
    if not tem_aug_add:
        return "Atualize carga_setor6 usando += após criá-la."
    return "Após usar +=, a variável carga_setor6 deve ser >= 20."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 252,
    "titulo": "Incremento Direto com += na Cidade 06",
    "conceito_logica": "Atualização de variável por adição incremental (+=)",
    "boas_vindas_aria": "Na Fase 252 você usa += para somar um reforço direto em carga_setor6.",
    "missoes": [
        {
            "titulo": "Atualizar carga_setor6 com += até >= 20",
            "objetivo": "Crie carga_setor6, use += e deixe o valor >= 20.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Operador += no Setor 6",
                    "paragrafos": [
                        "Escrever carga_setor6 += 10 soma 10 ao valor atual e guarda o resultado na própria variável.",
                        "É a forma direta de escrever carga_setor6 = carga_setor6 + 10.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Defina carga_setor6 inicialmente, aplique += e termine com carga_setor6 >= 20.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Operador", "Use carga_setor6 += valor."],
                ["Resultado", "carga_setor6 >= 20."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Carga da Cidade 06 incrementada! Energia atual: {energia}.",
            "dicas": [
                "Comece com carga_setor6 = 12.",
                "Use carga_setor6 += 10.",
                "12 + 10 resulta em 22 (>= 20).",
            ],
        }
    ],
}