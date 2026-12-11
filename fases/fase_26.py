# -*- coding: utf-8 -*-
"""Fase 26: Proporções, Percentuais e Balanço de Recursos — Capítulo 26 da reconstrução."""
import ast


def _tem_operacao_proporcao(arvore):
    tem_mult = False
    tem_div = False
    for no in ast.walk(arvore):
        if isinstance(no, ast.BinOp):
            if isinstance(no.op, ast.Mult):
                tem_mult = True
            elif isinstance(no.op, (ast.Div, ast.FloorDiv)):
                tem_div = True
    return tem_mult or tem_div


def _eh_numero(val):
    return isinstance(val, (int, float)) and not isinstance(val, bool)


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_operacao_proporcao(arvore):
        return "Use multiplicação (*) ou divisão (/ ou //) para calcular proporção ou percentual."
    if not saida.strip():
        return "Exiba o resultado calculado no terminal usando print(...)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_operacao_proporcao(arvore):
        return "Calcule a proporção ou meta usando multiplicação (*) ou divisão (/ ou //)."
    if not saida.strip():
        return "Exiba o balanço ou mensagem no terminal usando print(...)."
    return None


FASE = {
    "numero": 26,
    "titulo": "Proporções, Percentuais e Balanço de Recursos",
    "boas_vindas_aria": (
        "Capítulo 26 — Medindo Frações da Rede: Entender o total ajuda, mas "
        "calcular frações e percentuais mostra quanto de um recurso já foi "
        "aproveitado em cada setor!"
    ),
    "regras_ast": [
        ["Cálculos de proporção", "Use * ou / (ou //) para calcular frações, partes ou percentuais."],
        ["Saída com print(...)", "Mostre o resultado no terminal, podendo usar f-strings."],
        ["Valores livres", "Escolha os números e a história de recursos que fizer sentido para você."],
    ],
    "missoes": [
        {
            "titulo": "Calculando Fração ou Percentual",
            "objetivo": "Use multiplicação (*) ou divisão (/ ou //) para calcular uma proporção ou percentual e exiba com print.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 130,
            "sucesso": (
                "Proporção calculada! A central agora enxerga com clareza a fatia "
                "de recurso utilizada. Energia atual: {energia}."
            ),
            "dicas": [
                "Por exemplo: use parte = 30, total = 120 e calcule proporcao = parte / total.",
                "Exiba o resultado com print(proporcao) ou com uma f-string.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: Quanto da Reserva Foi Usado?",
                    "paragrafos": [
                        "Um reservatório tem capacidade total e parte dele já foi consumida durante a tarde.",
                        "ARIA explica: 'Dividir ou multiplicar por 100 ajuda a transformar números brutos em leitura clara.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'ativos = 15\ntotal_nos = 60\nfração = ativos / total_nos\nprint(f"Fração ativa: {fração}")',
                },
            ],
        },
        {
            "titulo": "Meta de Expansão do Setor",
            "objetivo": "Calcule uma meta ou ajuste usando * ou / (ou //) e exiba o resultado no terminal.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 135,
            "sucesso": (
                "Meta de expansão definida! Os cálculos de proporção apoiaram o "
                "planejamento do setor. Energia atual: {energia}."
            ),
            "dicas": [
                "Por exemplo: calcule meta = capacidade_base * 2 ou ajuste = total_carga / 4.",
                "Mostre o resultado com print(...) no terminal.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Projetando o Próximo Passo",
                    "paragrafos": [
                        "Com os dados estabilizados, a equipe projeta metas proporcionais para a próxima etapa da rede.",
                        "ARIA orienta: 'Combine contas simples com mensagens claras para facilitar a leitura.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'base_mw = 80\ndobro_meta = base_mw * 2\nprint(f"Meta projetada: {dobro_meta}")',
                },
            ],
        },
    ],
}