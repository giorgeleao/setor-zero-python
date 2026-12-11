# -*- coding: utf-8 -*-
"""Fase 33: Acumuladores Condicionais — Capítulo 33 da reconstrução."""
import ast


def _tem_for(arvore):
    return any(isinstance(no, ast.For) for no in ast.walk(arvore))


def _tem_if(arvore):
    return any(isinstance(no, ast.If) for no in ast.walk(arvore))


def _tem_acumulador(arvore):
    for no in ast.walk(arvore):
        if isinstance(no, ast.AugAssign) and isinstance(no.op, ast.Add):
            return True
        if isinstance(no, ast.Assign) and len(no.targets) == 1 and isinstance(no.targets[0], ast.Name):
            if isinstance(no.value, ast.BinOp) and isinstance(no.value.op, ast.Add):
                return True
    return False


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_for(arvore) or not _tem_if(arvore):
        return "Use 'for' e 'if' para somar apenas os valores que atendem à condição."
    if not _tem_acumulador(arvore):
        return "Acumule a soma usando += (ou var = var + ...) dentro do bloco."
    if not saida.strip():
        return "Exiba o total acumulado usando print(...)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_for(arvore) or not _tem_if(arvore):
        return "Use 'for' e 'if' para acumular um subtotal ou total condicional."
    if not _tem_acumulador(arvore):
        return "Atualize a variável acumuladora com += ou soma."
    if not saida.strip():
        return "Exiba o valor acumulado no terminal com print(...)."
    return None


FASE = {
    "numero": 33,
    "titulo": "Acumuladores Condicionais",
    "boas_vindas_aria": (
        "Capítulo 33 — Somando Só o Que Importa: Às vezes não queremos somar "
        "tudo de uma vez, mas apenas os valores que passam por uma regra. Vamos "
        "juntar 'for', 'if' e acumulador!"
    ),
    "regras_ast": [
        ["for + if + acumulador", "Some valores apenas quando a condição do if for atendida."],
        ["Inicialização prévia", "Crie a variável acumuladora (ex.: total = 0) antes do laço."],
        ["Saída com print(...)", "Mostre o resultado final fora do laço."],
    ],
    "missoes": [
        {
            "titulo": "Soma Condicional de Cargas",
            "objetivo": "Use 'for', 'if' e um acumulador (+=) para somar valores que atendam à regra e exiba com print.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 160,
            "sucesso": (
                "Soma condicional concluída! A central contabilizou apenas o que "
                "cumpriu o critério definido. Energia atual: {energia}."
            ),
            "dicas": [
                "Comece com total_filtrado = 0 antes do laço for.",
                "Dentro do if, faça total_filtrado += item e, fora do for, use print(total_filtrado).",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: Somando Apenas Leituras Válidas",
                    "paragrafos": [
                        "Um lote tem várias leituras, mas só as acima do limite devem entrar no total de energia útil.",
                        "ARIA explica: 'Colocar o acumulador dentro do if faz ele somar seletivamente.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": "valores = [10, 50, 20, 70]\ntotal_util = 0\nfor v in valores:\n    if v >= 50:\n        total_util += v\nprint(total_util)",
                },
            ],
        },
        {
            "titulo": "Balanço Seletivo do Setor",
            "objetivo": "Use 'for', 'if' e acumulador para calcular outro total condicional e exiba no terminal.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 165,
            "sucesso": (
                "Balanço seletivo salvo! O painel registrou o total calculado "
                "com precisão. Energia atual: {energia}."
            ),
            "dicas": [
                "Escolha uma lista e uma condição com if, acumulando em uma variável numérica.",
                "Exiba o total final com print(...) (pode usar f-string).",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Fechando o Subtotal do Turno",
                    "paragrafos": [
                        "A central precisa somar os aportes de um grupo específico para fechar o balanço do turno.",
                        "ARIA diz: 'Esse padrão é essencial em relatórios, filtros e automações.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'aportes = [15, 35, 25, 40]\nsubtotal = 0\nfor a in aportes:\n    if a > 20:\n        subtotal += a\nprint(f"Subtotal selecionado: {subtotal}")',
                },
            ],
        },
    ],
}