# -*- coding: utf-8 -*-
"""Fase 20: Integração do Setor Zero — Capítulo 20 da reconstrução."""
import ast


def _conta_estruturas_logicas(arvore):
    tipos = (ast.For, ast.While, ast.If, ast.FunctionDef, ast.List, ast.Dict)
    return sum(1 for no in ast.walk(arvore) if isinstance(no, tipos))


def _verificar_m1(arvore, saida, env, ini):
    if _conta_estruturas_logicas(arvore) < 2:
        return "Combine pelo menos duas estruturas da linguagem (ex.: lista, for, if ou def) para montar a rotina."
    if not saida.strip():
        return "Exiba o relatório da sua rotina no terminal usando print(...)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if _conta_estruturas_logicas(arvore) < 2:
        return "Use estruturas combinadas (ex.: lista com for/if ou função) para fechar o painel do setor."
    linhas = [linha.strip() for linha in saida.splitlines() if linha.strip()]
    if len(linhas) < 2:
        return "Exiba um resumo com pelo menos 2 linhas no terminal para encerrar o capítulo."
    return None


FASE = {
    "numero": 20,
    "titulo": "Integração do Setor Zero",
    "boas_vindas_aria": (
        "Capítulo 20 — A Cidade Ganha Ritmo: Chegamos ao fim do Bloco 4! Agora "
        "é hora de juntar o que você aprendeu para gerar relatórios e rotinas "
        "do Setor Zero com a sua própria assinatura."
    ),
    "regras_ast": [
        ["Combinação livre", "Junte estruturas como listas, dicionários, for, if ou def."],
        ["Saída clara", "Mostre o resultado da sua lógica no terminal com print(...)."],
        ["Autoria total", "Resolva do seu jeito, com lógica funcional e limpa."],
    ],
    "missoes": [
        {
            "titulo": "Rotina Integrada de Monitoramento",
            "objetivo": "Combine estruturas Python (como lista, for, if ou def) para monitorar dados e exibir no terminal.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 105,
            "sucesso": (
                "Rotina de monitoramento integrada! O Setor Zero opera com mais "
                "autonomia e clareza. Energia atual: {energia}."
            ),
            "dicas": [
                "Por exemplo: crie uma lista de valores, percorra com for e use if para destacar algo.",
                "Exiba a saída com print(...) dentro ou fora do laço.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: Juntando as Peças da Central",
                    "paragrafos": [
                        "Os sistemas isolados já funcionam, mas a central quer ver tudo operando em conjunto em uma rotina só.",
                        "ARIA diz: 'É aqui que você mostra o seu estilo de resolver problemas em Python.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'setores_ok = [1, 2, 3]\nfor s in setores_ok:\n    if s >= 2:\n        print(f"Setor {s} em operação plena")',
                },
            ],
        },
        {
            "titulo": "Resumo Operacional do Bloco 4",
            "objetivo": "Crie uma solução integrada que exiba pelo menos 2 linhas de resumo no terminal.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 120,
            "sucesso": (
                "Bloco 4 concluído com louvor! Você consolidou médias, extremos, "
                "faixas, funções condicionais e integração de código. Energia atual: {energia}."
            ),
            "dicas": [
                "Combine duas ou mais estruturas (ex.: lista, for, if, def) e gere pelo menos 2 linhas com print(...).",
                "Use sua própria história ou dados do Setor Zero para fechar o capítulo.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Balanço da Reconstrução",
                    "paragrafos": [
                        "Com o Bloco 4 concluído, os registros mostram o avanço real da cidade e preparam o terreno para o próximo salto.",
                        "ARIA celebra: 'Cada linha que você escreve com lógica própria te aproxima de criar projetos completos.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'def resumo_rede():\n    print("Sensores ativos: ok")\n    print("Médias e alertas: sincronizados")\n\nresumo_rede()',
                },
            ],
        },
    ],
}