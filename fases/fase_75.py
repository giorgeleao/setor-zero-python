# -*- coding: utf-8 -*-
"""Fase 75 — Cidade 02: Malha Conectada | Conceito: testar se um valor está dentro de um intervalo."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_if = any(isinstance(no, ast.If) for no in ast.walk(arvore))
    tem_and = any(isinstance(no, ast.BoolOp) and isinstance(no.op, ast.And) for no in ast.walk(arvore))
    tem_comp_enc = any(isinstance(no, ast.Compare) and len(no.comparators) >= 2 for no in ast.walk(arvore))
    na_faixa = env.get("na_faixa")
    if tem_if and (tem_and or tem_comp_enc) and isinstance(na_faixa, bool) and na_faixa is True:
        return None
    if not tem_if:
        return "Use um bloco if para verificar se o valor está dentro do intervalo permitido."
    if not (tem_and or tem_comp_enc):
        return "Teste limite inferior e superior juntos (com and ou comparação encadeada)."
    return "A variável na_faixa deve ficar True quando o valor estiver dentro da faixa."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 75,
    "titulo": "Janela Operacional da Rede",
    "conceito_logica": "Validação de intervalo numérico (mínimo e máximo)",
    "boas_vindas_aria": "Na Fase 75 você confere se uma leitura está dentro de uma janela segura — nem baixa demais, nem alta demais.",
    "missoes": [
        {
            "titulo": "Validar valor dentro do intervalo",
            "objetivo": "Verifique limite mínimo e máximo com if e defina na_faixa = True.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Intervalo válido",
                    "paragrafos": [
                        "Muitos sistemas exigem que um número fique entre dois limites, como de 10 até 50.",
                        "Você pode testar os dois lados com and ou encadeando comparações.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Crie uma variável dentro da faixa (ex.: 10 a 50), valide com if e defina na_faixa = True.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Condicional", "Use if testando limite inferior e superior."],
                ["Resultado", "na_faixa deve ser True."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Janela operacional validada! Energia atual: {energia}.",
            "dicas": [
                "Defina valor = 25 (que está entre 10 e 50).",
                "Use if valor >= 10 and valor <= 50:.",
                "Dentro do if, escreva na_faixa = True.",
            ],
        }
    ],
}