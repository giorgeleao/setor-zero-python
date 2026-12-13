# -*- coding: utf-8 -*-
"""Fase 63 — Cidade 02: Malha Conectada | Conceito: condição alternativa com or."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_or = any(isinstance(no, ast.BoolOp) and isinstance(no.op, ast.Or) for no in ast.walk(arvore))
    rota_ok = env.get("rota_ok")
    if tem_or and isinstance(rota_ok, bool) and rota_ok is True:
        return None
    if not tem_or:
        return "Use o operador lógico or para aceitar a rota se pelo menos uma condição for verdadeira."
    return "A variável rota_ok precisa terminar com True."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 63,
    "titulo": "Rota Alternativa com or",
    "conceito_logica": "Operador lógico or (ao menos uma condição verdadeira)",
    "boas_vindas_aria": "Na Fase 63 você usa or para manter a rota ativa se a linha principal ou a linha reserva estiver ok.",
    "missoes": [
        {
            "titulo": "Ativar rota_ok com or",
            "objetivo": "Use or para validar pelo menos uma condição e deixar rota_ok = True.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Operador or",
                    "paragrafos": [
                        "A expressão A or B é verdadeira quando A é verdadeiro, B é verdadeiro ou ambos são verdadeiros.",
                        "Só é falsa quando todas as partes forem falsas.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Use or com comparações e faça rota_ok ficar True.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Operador", "Inclua uma expressão lógica com or."],
                ["Resultado", "rota_ok deve ser True ao final."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Rota alternativa confirmada com or! Energia atual: {energia}.",
            "dicas": [
                "Crie duas variáveis, como linha_a = 0 e linha_b = 1.",
                "Use or para testar se linha_a == 1 or linha_b == 1.",
                "Atribua True à variável rota_ok.",
            ],
        }
    ],
}