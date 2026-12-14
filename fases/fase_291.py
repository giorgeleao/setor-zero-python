# -*- coding: utf-8 -*-
"""Fase 291 — Cidade 06 | Conceito: guardar comparação com == diretamente em variável."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_assign_eq = any(
        isinstance(no, ast.Assign)
        and any(isinstance(t, ast.Name) and t.id == "sincronia_setor6" for t in no.targets)
        and isinstance(no.value, ast.Compare)
        and any(isinstance(op, ast.Eq) for op in no.value.ops)
        for no in ast.walk(arvore)
    )
    val = env.get("sincronia_setor6")
    if tem_assign_eq and isinstance(val, bool) and val is True:
        return None
    if not tem_assign_eq:
        return "Atribua diretamente uma comparação com == à variável sincronia_setor6."
    return "A comparação com == deve resultar em True para sincronia_setor6."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 291,
    "titulo": "Sincronia com == no Encerramento do Setor 6",
    "conceito_logica": "Armazenar resultado booleano de igualdade (==) diretamente em variável",
    "boas_vindas_aria": "Na Fase 291 você guarda o resultado de uma comparação com == direto em sincronia_setor6.",
    "missoes": [
        {
            "titulo": "Definir sincronia_setor6 = True com ==",
            "objetivo": "Faça sincronia_setor6 receber uma comparação com == que avalie como True.",
            "secoes": [
                {
                    "titulo": "Novo conceito: == direto na atribuição",
                    "paragrafos": [
                        "Escrever sincronia_setor6 = canal_a == canal_b guarda True quando os dois sinais coincidem.",
                        "É uma forma direta de validar alinhamento antes de fechar o setor.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Defina dois valores iguais e faça sincronia_setor6 receber a comparação com ==.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Atribuição", "sincronia_setor6 deve receber comparação com ==."],
                ["Resultado", "sincronia_setor6 deve ser True."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Sincronia da Cidade 06 confirmada! Energia atual: {energia}.",
            "dicas": [
                "Defina canal_a = 18 e canal_b = 18.",
                "Escreva sincronia_setor6 = canal_a == canal_b.",
                "18 == 18 resulta em True.",
            ],
        }
    ],
}