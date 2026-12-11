# -*- coding: utf-8 -*-
"""Fase 16: Médias e Balanços da Rede — Capítulo 16 da reconstrução."""
import ast


def _tem_for(arvore):
    return any(isinstance(no, ast.For) for no in ast.walk(arvore))


def _tem_divisao(arvore):
    return any(
        isinstance(no, ast.BinOp) and isinstance(no.op, (ast.Div, ast.FloorDiv))
        for no in ast.walk(arvore)
    )


def _eh_numero(val):
    return isinstance(val, (int, float)) and not isinstance(val, bool)


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_for(arvore):
        return "Use um laço 'for' para somar os valores da lista antes de calcular a média."
    if not _tem_divisao(arvore):
        return "Use divisão (/ ou //) para calcular a média a partir da soma e da quantidade de itens."
    if "media" not in env or not _eh_numero(env["media"]):
        return "Guarde o resultado do cálculo na variável 'media'."
    if not saida.strip():
        return "Exiba o valor de 'media' usando print(media)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_for(arvore):
        return "Use um laço 'for' para percorrer a lista e calcular a média do lote."
    if not _tem_divisao(arvore):
        return "Calcule a média usando divisão (/ ou //)."
    if not saida.strip():
        return "Exiba uma mensagem ou o resultado da média no terminal usando print(...)."
    return None


FASE = {
    "numero": 16,
    "titulo": "Médias e Balanços da Rede",
    "boas_vindas_aria": (
        "Capítulo 16 — Medindo o Ritmo da Cidade: Somar cargas mostra o total, "
        "mas calcular a média ajuda a enxergar como cada bloco está operando no "
        "dia a dia."
    ),
    "regras_ast": [
        ["Laço for + divisão", "Some os valores com for e divida pelo total de elementos (/ ou //)."],
        ["Variável media", "Na primeira missão, armazene o resultado em media."],
        ["Dados livres", "Escolha os números da sua lista e exiba o resultado com print(...)."],
    ],
    "missoes": [
        {
            "titulo": "Média de Tensão dos Nós",
            "objetivo": "Calcule a média de uma lista de números usando 'for' e divisão, guarde em 'media' e exiba.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 85,
            "sucesso": (
                "Média de tensão registrada! O centro de controle agora acompanha o "
                "equilíbrio médio da rede. Energia atual: {energia}."
            ),
            "dicas": [
                "Crie tensoes = [110, 120, 130], soma = 0 e use for t in tensoes: para somar.",
                "Depois do laço, calcule media = soma / len(tensoes) e exiba com print(media).",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: Equilibrando a Tensão",
                    "paragrafos": [
                        "Vários nós enviaram leituras de tensão. Uma média equilibrada evita sobrecarga em pontos isolados.",
                        "ARIA explica: 'A média junta dois passos clássicos: acumular com for e dividir pela quantidade de itens.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": "amostras = [20, 40]\ntotal = 0\nfor x in amostras:\n    total += x\nmedia_amostras = total / len(amostras)\nprint(media_amostras)",
                },
            ],
        },
        {
            "titulo": "Boletim Médio de Consumo",
            "objetivo": "Calcule a média de uma lista de consumos e exiba o resultado no terminal.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 90,
            "sucesso": (
                "Boletim médio publicado! A equipe de planejamento já pode prever "
                "o gasto diário do setor. Energia atual: {energia}."
            ),
            "dicas": [
                "Use uma lista como gastos = [30, 50, 70] e some com um laço for.",
                "Divida pela quantidade de itens e exiba com print(...) (você pode usar f-string!).",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Previsão de Consumo",
                    "paragrafos": [
                        "Os engenheiros querem um resumo médio do consumo antes de liberar novas ligações residenciais.",
                        "ARIA sugere: 'Mostre a média de forma clara para o painel de planejamento.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'valores = [10, 20, 30]\nacum = 0\nfor v in valores:\n    acum += v\nres = acum / len(valores)\nprint(f"Média calculada: {res}")',
                },
            ],
        },
    ],
}