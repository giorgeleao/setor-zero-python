# -*- coding: utf-8 -*-
"""Fase 405 — Formatar cabeçalho de relatório em função."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "titulo": "cidade 09", "ciclo": 405}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina cabecalho(tit, cic) retornando f'[{tit.upper()}#{cic}]', chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "titulo": "cidade 09", "ciclo": 405}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba len(cabecalho(titulo, ciclo)) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 405,
    "titulo": "Cabeçalho Padrão",
    "conceito_logica": "Padronizar rótulos com f-string e .upper() dentro de função",
    "boas_vindas_aria": "Fase 405: cabecalho() mantém todos os relatórios da Cidade 09 no mesmo formato.",
    "missoes": [
        {
            "titulo": "Criar cabecalho(tit, cic) e formatar título e ciclo",
            "objetivo": "Defina cabecalho(tit, cic) retornando f\"[{tit.upper()}#{cic}]\", chame e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Combinar f-string com .upper() padroniza títulos em funções reutilizáveis."]},
                {"titulo": "História e contexto", "paragrafos": ["Formate titulo = \"cidade 09\" e ciclo = 405 como cabeçalho."]},
                {"titulo": "Exemplo neutro", "exemplo": 'def tag(nome, num):\n    return f"[{nome.upper()}#{num}]"\n\nprint(tag("setor", 1))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina cabecalho(tit, cic), chame e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Cabeçalho formatado! Energia atual: {energia}.",
            "dicas": ["Retorne f\"[{tit.upper()}#{cic}]\" e chame print(cabecalho(titulo, ciclo))."],
        },
        {
            "titulo": "Medir o tamanho do cabeçalho gerado com len()",
            "objetivo": "Use print(len(cabecalho(titulo, ciclo))) para exibir o comprimento.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Checar len() do cabeçalho ajuda a evitar cortes em displays estreitos."]},
                {"titulo": "História e contexto", "paragrafos": ["Exiba quantos caracteres tem o cabeçalho gerado."]},
                {"titulo": "Exemplo neutro", "exemplo": 'def tag(nome, num):\n    return f"[{nome.upper()}#{num}]"\n\nprint(len(tag("setor", 1)))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba len(cabecalho(titulo, ciclo)) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Tamanho do cabeçalho exibido! Energia atual: {energia}.",
            "dicas": ["Escreva print(len(cabecalho(titulo, ciclo)))."],
        },
    ],
}
