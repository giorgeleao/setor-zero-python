# -*- coding: utf-8 -*-
"""Fase 16: Ponte Retrátil — Valor absoluto com abs() no Setor Zero."""
import ast


def _tem_chamada(arvore, nome_func):
    return any(
        isinstance(no, ast.Call)
        and isinstance(no.func, ast.Name)
        and no.func.id == nome_func
        for no in ast.walk(arvore)
    )


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_chamada(arvore, "abs"):
        return "Use abs(...) para obter o valor absoluto (sem sinal negativo)."
    dist = env.get("desnivel_abs")
    if not isinstance(dist, (int, float)) or isinstance(dist, bool) or dist <= 0:
        return "Guarde um número positivo (maior que zero) na variável desnivel_abs."
    return None


def _verificar_m2(arvore, saida, env, ini):
    dist = env.get("desnivel_abs")
    if not isinstance(dist, (int, float)) or isinstance(dist, bool) or dist <= 0:
        return "Defina desnivel_abs usando abs(...) antes de imprimir."
    linhas = [linha.strip() for linha in saida.splitlines() if linha.strip()]
    if not _tem_chamada(arvore, "print") or not linhas:
        return "Use print(desnivel_abs) para exibir a distância no console."
    return None


FASE = {
    "numero": 16,
    "titulo": "Ponte Retrátil",
    "boas_vindas_aria": (
        "Capítulo 2 — Primeiros Passos: A estufa já está regulada. Agora a ponte "
        "do canal precisa medir o desnível sem sinal negativo usando abs()."
    ),
    "regras_ast": [
        ["abs(...)", "Retorna o valor absoluto de um número (remove o sinal de menos)."],
        ["print(...)", "Exibe o valor na tela do terminal."],
        ["Sem exec/eval", "Validação segura pela árvore sintática (AST)."],
    ],
    "missoes": [
        {
            "titulo": "Calcular Desnível Positivo",
            "objetivo": "Use abs(...) em um número negativo e guarde o resultado em desnivel_abs.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 15,
            "sucesso": (
                "O motor leu a distância positiva e alinhou o encaixe da ponte "
                "sobre o canal! Energia atual: {energia}."
            ),
            "dicas": [
                "Passe um número negativo dentro de abs(...), como abs(-12), e guarde em desnivel_abs.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: Travessia do Canal",
                    "paragrafos": [
                        "Uma extremidade da ponte está abaixo do nível de referência, marcando um número negativo no sensor.",
                        "ARIA orienta: 'Para saber apenas o tamanho do ajuste, abs() transforma o valor negativo em positivo.'",
                    ],
                },
                {
                    "titulo": "O que fazer",
                    "paragrafos": [
                        "Use abs(...) sobre um número negativo e salve em desnivel_abs.",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": "diferenca = -7\nmodulo = abs(diferenca)\nprint(modulo)",
                },
            ],
        },
        {
            "titulo": "Exibir Ajuste na Ponte",
            "objetivo": "Mostre desnivel_abs na tela usando print(...).",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 20,
            "sucesso": (
                "A ponte travou no nível certo e acendeu os balizadores "
                "da passarela! Energia atual: {energia}."
            ),
            "dicas": [
                "Escreva print(desnivel_abs) para exibir o resultado na saída.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Passarela Alinhada",
                    "paragrafos": [
                        "O valor positivo está calculado; agora o painel da ponte precisa exibi-lo.",
                        "ARIA diz: 'Chame print(desnivel_abs) para confirmar o alinhamento.'",
                    ],
                },
                {
                    "titulo": "O que fazer",
                    "paragrafos": [
                        "Mantenha desnivel_abs e use print(desnivel_abs) para mostrar na tela.",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": "folga = -4\nvalor_limpo = abs(folga)\nprint(valor_limpo)",
                },
            ],
        },
    ],
}