# -*- coding: utf-8 -*-
"""Fase 100 — Cidade 02: Malha Conectada | Conceito: conclusão completa do ciclo de 50 fases (1–100)."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_func_ret = any(
        isinstance(no, ast.FunctionDef) and any(isinstance(sub, ast.Return) for sub in ast.walk(no))
        for no in ast.walk(arvore)
    )
    tem_loop = any(isinstance(no, (ast.For, ast.While)) for no in ast.walk(arvore))
    tem_if = any(isinstance(no, ast.If) for no in ast.walk(arvore))
    tem_print = any(
        isinstance(no, ast.Expr)
        and isinstance(no.value, ast.Call)
        and isinstance(no.value.func, ast.Name)
        and no.value.func.id == "print"
        for no in ast.walk(arvore)
    )
    nucleo = env.get("nucleo_malha")
    if (
        tem_func_ret
        and tem_loop
        and tem_if
        and tem_print
        and isinstance(nucleo, (int, float))
        and not isinstance(nucleo, bool)
        and nucleo >= 25
        and len(saida.strip()) > 0
    ):
        return None
    if not (tem_func_ret and tem_loop and tem_if):
        return "Combine função com return (def/return), um laço (for/while) e uma decisão if."
    if not tem_print or len(saida.strip()) == 0:
        return "Exiba o encerramento da Malha Conectada usando print(...)."
    return "Faça nucleo_malha atingir pelo menos 25."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 20


FASE = {
    "numero": 100,
    "titulo": "Fechamento da Cidade 02",
    "conceito_logica": "Síntese final do ciclo (função com return, laço, decisão e print)",
    "boas_vindas_aria": "Fase 100! Ao concluir as 50 fases deste ciclo, você conquista a figurinha da Cidade 02 finalizada e abre caminho para a Cidade 03!",
    "missoes": [
        {
            "titulo": "Consolidar o núcleo da Malha Conectada",
            "objetivo": "Use função com return, laço, if e print() com nucleo_malha >= 25.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Integração completa de lógica",
                    "paragrafos": [
                        "Nesta etapa final do ciclo, você une função com retorno, repetição, decisão e saída em um mesmo programa.",
                        "Cada bloco cumpre uma função clara para o sistema funcionar sem falhas.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Defina função com return, use laço e if para alcançar nucleo_malha >= 25 e exiba saída com print().",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estruturas", "Inclua def + return, laço (for/while), if e print()."],
                ["Resultado", "nucleo_malha >= 25 e saída não vazia."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Cidade 02 concluída! Energia atual: {energia}.",
            "dicas": [
                "Crie uma função com def e return, e chame a função.",
                "Use nucleo_malha = 0, um for i in range(5): com if i >= 0: nucleo_malha += 5.",
                "Chame print('Cidade 02 concluida') ao final.",
            ],
        }
    ],
}