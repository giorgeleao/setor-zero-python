# -*- coding: utf-8 -*-
"""Fase 18: Faixas Seguras e Validação de Intervalos — Capítulo 18 da reconstrução."""
import ast


def _tem_if(arvore):
    return any(isinstance(no, ast.If) for no in ast.walk(arvore))


def _tem_comparacao(arvore):
    return any(isinstance(no, ast.Compare) for no in ast.walk(arvore))


def _eh_numero(val):
    return isinstance(val, (int, float)) and not isinstance(val, bool)


def _verificar_m1(arvore, saida, env, ini):
    if "valor" not in env or not _eh_numero(env["valor"]):
        return "Defina a variável numérica 'valor' antes de testar a faixa segura."
    if not _tem_if(arvore) or not _tem_comparacao(arvore):
        return "Use 'if' com comparações para verificar se 'valor' está dentro da faixa."
    if not saida.strip():
        return "Exiba uma mensagem no terminal informando se o valor está na faixa ou fora dela."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if "codigo_ok" not in env and "nivel" not in env:
        return "Crie uma variável como 'nivel' ou 'codigo_ok' para validar a regra da comporta."
    if not _tem_if(arvore):
        return "Use uma estrutura condicional 'if' para validar a condição da comporta."
    if not saida.strip():
        return "Exiba o resultado da validação com print(...)."
    return None


FASE = {
    "numero": 18,
    "titulo": "Faixas Seguras e Validação de Intervalos",
    "boas_vindas_aria": (
        "Capítulo 18 — Limites de Segurança: Muitos problemas em sistemas nascem "
        "quando um valor foge da faixa permitida. Vamos validar intervalos e "
        "regras antes de liberar operações na cidade!"
    ),
    "regras_ast": [
        ["if + comparações", "Use operadores como >=, <=, > ou < (ou encadeamento) dentro do if."],
        ["Mensagens livres", "Escreva os diagnósticos da faixa do seu jeito."],
        ["Prevenção de falhas", "Valide antes de executar o próximo passo."],
    ],
    "missoes": [
        {
            "titulo": "Checando Faixa Operacional",
            "objetivo": "Crie 'valor' e use 'if' com comparações para exibir se está dentro ou fora da faixa segura.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 95,
            "sucesso": (
                "Validação de intervalo concluída! A central verificou a faixa "
                "operacional sem falhas. Energia atual: {energia}."
            ),
            "dicas": [
                "Defina valor = 75 e teste se está entre limites (ex.: if valor >= 50 and valor <= 100:).",
                "Exiba suas mensagens com print(...) dentro do bloco.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: A Janela de Pressão Segura",
                    "paragrafos": [
                        "Um regulador só opera bem quando o valor fica dentro de uma faixa definida por você.",
                        "ARIA explica: 'Checar limites inferior e superior evita que o sistema aceite valores extremos por engano.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'taxa = 60\nif taxa >= 20 and taxa <= 80:\n    print("Taxa dentro da janela segura")\nelse:\n    print("Taxa fora da janela")',
                },
            ],
        },
        {
            "titulo": "Trava de Segurança da Comporta",
            "objetivo": "Crie uma variável de controle (ex.: 'nivel') e use 'if' para validar e exibir o estado.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 100,
            "sucesso": (
                "Trava da comporta calibrada! O sistema só avança quando a "
                "condição de segurança é respeitada. Energia atual: {energia}."
            ),
            "dicas": [
                "Defina nivel = 85 (ou outro número) e use if nivel >= 50: para liberar.",
                "Use else: para exibir o aviso quando não estiver liberado.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Protegendo o Canal Principal",
                    "paragrafos": [
                        "Antes de abrir o canal principal de distribuição, o controlador exige uma verificação clara de segurança.",
                        "ARIA reforça: 'Pequenas validações evitam grandes prejuízos em sistemas reais.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'carga_min = 70\nif carga_min >= 50:\n    print("Comporta liberada")\nelse:\n    print("Aguardando carga mínima")',
                },
            ],
        },
    ],
}