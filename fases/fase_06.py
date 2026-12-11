# -*- coding: utf-8 -*-
"""Fase 6: Rotas Seguras com Condições Compostas — Capítulo 6 da reconstrução."""
import ast


def _tem_if(arvore):
    return any(isinstance(no, ast.If) for no in ast.walk(arvore))


def _tem_op_logico(arvore):
    return any(isinstance(no, ast.BoolOp) for no in ast.walk(arvore))


def _eh_numero(val):
    return isinstance(val, (int, float)) and not isinstance(val, bool)


def _verificar_m1(arvore, saida, env, ini):
    if "energia_ok" not in env or not isinstance(env["energia_ok"], bool):
        return "Defina a variável booleana 'energia_ok' (True ou False) antes de testar a rota."
    if "via_livre" not in env or not isinstance(env["via_livre"], bool):
        return "Defina a variável booleana 'via_livre' (True ou False) antes de testar a rota."
    if not _tem_if(arvore) or not _tem_op_logico(arvore):
        return "Use um comando if combinando condições com 'and' para liberar a via."
    if not saida.strip():
        return "Exiba uma mensagem no terminal informando o resultado da verificação da rota."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if "manutencao" not in env or not isinstance(env["manutencao"], bool):
        return "Defina a variável booleana 'manutencao' (True ou False)."
    if "alerta" not in env or not isinstance(env["alerta"], bool):
        return "Defina a variável booleana 'alerta' (True ou False)."
    if not _tem_if(arvore) or not _tem_op_logico(arvore):
        return "Use um comando if combinando condições com 'or' para acionar o desvio."
    if not saida.strip():
        return "Exiba uma mensagem no terminal indicando o estado do desvio."
    return None


FASE = {
    "numero": 6,
    "titulo": "Rotas Seguras com Condições Compostas",
    "boas_vindas_aria": (
        "Capítulo 6 — A Malha Viária Desperta: Os primeiros veículos e drones de "
        "entrega estão prontos para circular, mas uma rota só é segura quando "
        "mais de uma condição é checada ao mesmo tempo."
    ),
    "regras_ast": [
        ["if com and / or", "Combine duas ou mais condições lógicas dentro do teste do if."],
        ["Booleanos (True / False)", "Use True e False (com inicial maiúscula em Python)."],
        ["Mensagens livres", "Escreva os avisos da rota do seu jeito."],
    ],
    "missoes": [
        {
            "titulo": "Liberar Via Principal",
            "objetivo": "Crie energia_ok e via_livre (True/False) e use 'and' no if para exibir sua mensagem.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 40,
            "sucesso": (
                "A Via Principal foi liberada com segurança! Os primeiros sinais de "
                "trânsito iluminaram o asfalto. Energia atual: {energia}."
            ),
            "dicas": [
                "Defina energia_ok = True e via_livre = True (sem aspas).",
                "Escreva if energia_ok and via_livre: e indente um print(...) abaixo.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: O Semáforo da Avenida Central",
                    "paragrafos": [
                        "Um comboio de suprimentos aguarda na entrada da Avenida Central. Só faz sentido abrir o sinal se houver energia_ok E via_livre.",
                        "ARIA explica: 'Com o operador and, o bloco roda apenas quando ambas as condições são verdadeiras.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'chave_a = True\nchave_b = True\nif chave_a and chave_b:\n    print("Comporta aberta")',
                },
            ],
        },
        {
            "titulo": "Desvio por Precaução",
            "objetivo": "Crie manutencao e alerta (True/False) e use 'or' no if para exibir sua mensagem.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 45,
            "sucesso": (
                "Rota alternativa configurada! O tráfego seguiu sem travar mesmo com "
                "avisos na pista. Energia atual: {energia}."
            ),
            "dicas": [
                "Defina manutencao e alerta com valores booleanos (True ou False).",
                "Use if manutencao or alerta: e exiba sua mensagem no bloco indentado.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Rota Alternativa no Cruzamento Sul",
                    "paragrafos": [
                        "Se houver manutencao OU alerta no trecho sul, o sistema precisa desviar a passagem antes que haja congestionamento.",
                        "ARIA orienta: 'Use or quando basta uma das condições ser verdadeira para disparar o aviso.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'chuva = False\nneblina = True\nif chuva or neblina:\n    print("Faróis de neblina ativos")',
                },
            ],
        },
    ],
}