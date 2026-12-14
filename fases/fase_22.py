# -*- coding: utf-8 -*-
"""Fase 22 — Verificar trechos e substituir palavras em textos."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "log": "ERRO: falha na bobina 2"}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Verifique com in se um trecho existe em log e exiba uma mensagem com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "status": "Rede Offline"}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Use .replace(...) na variável status e exiba o novo texto com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 22,
    "titulo": "Scanner de Logs",
    "conceito_logica": "Procurar trechos com in e trocar palavras com .replace()",
    "boas_vindas_aria": "Fase 22: vamos inspecionar logs de texto e atualizar mensagens automaticamente.",
    "missoes": [
        {
            "titulo": "Detectar palavra-chave com in",
            "objetivo": "Use if \"ERRO\" in log: e exiba um alerta com print().",
            "secoes": [
                {
                    "titulo": "O que você vai aprender",
                    "paragrafos": [
                        "O operador in verifica se um pedaço de texto está contido dentro de outro texto (ou se um item está em uma lista).",
                    ],
                },
                {
                    "titulo": "História e contexto",
                    "paragrafos": [
                        "A variável log contém \"ERRO: falha na bobina 2\". O monitor precisa detectar a palavra \"ERRO\".",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "exemplo": 'aviso = "ALERTA: nivel baixo"\nif "ALERTA" in aviso:\n    print("Atencao necessaria")',
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Teste se \"ERRO\" está em log usando if e imprima uma resposta com print().",
                    ],
                },
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Falha identificada no log! Energia atual: {energia}.",
            "dicas": [
                "Escreva if \"ERRO\" in log: com dois-pontos no final.",
                "Indente o print() dentro do bloco if.",
            ],
        },
        {
            "titulo": "Atualizar texto com .replace()",
            "objetivo": "Use status.replace(\"Offline\", \"Online\") e exiba com print().",
            "secoes": [
                {
                    "titulo": "O que você vai aprender",
                    "paragrafos": [
                        "O método .replace(antigo, novo) devolve uma cópia do texto trocando todas as ocorrências do trecho antigo pelo novo.",
                    ],
                },
                {
                    "titulo": "História e contexto",
                    "paragrafos": [
                        "A rede foi restaurada, mas status ainda marca \"Rede Offline\". Atualize a mensagem.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "exemplo": 'frase = "Porta Fechada"\nprint(frase.replace("Fechada", "Aberta"))',
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Troque \"Offline\" por \"Online\" usando .replace() em status e exiba com print().",
                    ],
                },
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Status atualizado para Online! Energia atual: {energia}.",
            "dicas": [
                "Use status.replace(\"Offline\", \"Online\") dentro de print().",
                "Respeite letras maiúsculas e minúsculas exatamente como estão na string.",
            ],
        },
    ],
}