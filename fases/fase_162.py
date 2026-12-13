# -*- coding: utf-8 -*-
"""Fase 162 — Cidade 04 | Conceito: testar valor abaixo do piso (<) com if/else."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_if_else = any(isinstance(no, ast.If) and len(no.orelse) > 0 for no in ast.walk(arvore))
    deficit = env.get("deficit_detectado")
    if tem_if_else and isinstance(deficit, bool) and deficit is True:
        return None
    if not tem_if_else:
        return "Use if e else para testar se um valor está abaixo do limite (<) e definir deficit_detectado."
    return "A variável deficit_detectado deve ser True."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 162,
    "titulo": "Detecção de Déficit com <",
    "conceito_logica": "Comparação com menor que (<) em ramificação if / else",
    "boas_vindas_aria": "Na Fase 162 você usa < dentro de if e else para identificar quando um nível cai abaixo do mínimo.",
    "missoes": [
        {
            "titulo": "Confirmar deficit_detectado = True com <",
            "objetivo": "Use if e else com < para deixar deficit_detectado = True.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Abaixo do limite (<)",
                    "paragrafos": [
                        "Testar nivel < minimo identifica quando a leitura ficou abaixo do patamar exigido.",
                        "Com if e else, você trata tanto o déficit quanto a situação normal.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Defina variáveis de nível e mínimo, use if e else com < e deixe deficit_detectado = True.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estrutura", "Use if e else."],
                ["Resultado", "deficit_detectado deve ser True."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Déficit verificado com sucesso! Energia atual: {energia}.",
            "dicas": [
                "Crie nivel = 12 e minimo = 20.",
                "Use if nivel < minimo: deficit_detectado = True else: deficit_detectado = False.",
                "12 < 20 é verdadeiro.",
            ],
        }
    ],
}