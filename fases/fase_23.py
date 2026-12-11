# -*- coding: utf-8 -*-
"""Fase 23: Manipulação e Limpeza de Textos — Capítulo 23 da reconstrução."""
import ast


def _tem_chamada_metodo_str(arvore):
    for no in ast.walk(arvore):
        if isinstance(no, ast.Call) and isinstance(no.func, ast.Attribute):
            if no.func.attr in ("strip", "upper", "lower", "replace", "split", "title"):
                return True
    return False


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_chamada_metodo_str(arvore):
        return "Use um método de texto como .strip(), .upper(), .lower() ou .replace()."
    if not saida.strip():
        return "Exiba o texto transformado usando print(...)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_chamada_metodo_str(arvore):
        return "Use métodos de texto (como .strip(), .upper(), .lower() ou .replace()) para padronizar a saída."
    if not saida.strip():
        return "Exiba o resultado padronizado no terminal usando print(...)."
    return None


FASE = {
    "numero": 23,
    "titulo": "Manipulação e Limpeza de Textos",
    "boas_vindas_aria": (
        "Capítulo 23 — Mensagens Sem Ruído: Na vida real, textos chegam com "
        "espaços sobrando ou letras misturadas. Vamos usar métodos de string "
        "para limpar e padronizar comunicações no Setor Zero!"
    ),
    "regras_ast": [
        ["Métodos de texto", "Use métodos como .strip(), .upper(), .lower() ou .replace()."],
        ["Saída com print(...)", "Mostre o texto tratado no terminal."],
        ["Textos livres", "Escreva as frases e transformações que você quiser testar."],
    ],
    "missoes": [
        {
            "titulo": "Limpando Espaços e Ruídos",
            "objetivo": "Crie um texto, aplique um método como .strip() ou .replace() e exiba com print(...).",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 120,
            "sucesso": (
                "Texto limpo e processado! Os ruídos nas mensagens da rede foram "
                "tratados com clareza. Energia atual: {energia}."
            ),
            "dicas": [
                'Crie bruto = "  setor zero  " e use bruto.strip() para remover espaços nas pontas.',
                "Exiba o resultado com print(...).",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: Sinais Chegando com Espaços Extras",
                    "paragrafos": [
                        "Um terminal remoto enviou uma leitura cercada de espaços vazios que atrapalham o registro.",
                        "ARIA explica: 'Em Python, strings têm métodos prontos para limpar e ajustar textos.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'sinal = "  alerta ativo  "\nlimpo = sinal.strip()\nprint(limpo)',
                },
            ],
        },
        {
            "titulo": "Padronizando Avisos do Painel",
            "objetivo": "Use métodos de texto (como .upper(), .lower() ou .replace()) para formatar um aviso e exibir.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 125,
            "sucesso": (
                "Avisos padronizados! A comunicação entre os setores ficou mais "
                "uniforme e legível. Energia atual: {energia}."
            ),
            "dicas": [
                'Experimente .upper() para deixar em maiúsculas, .lower() para minúsculas ou .replace("a", "o").',
                "Exiba a versão final com print(...).",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Padronizando a Comunicação",
                    "paragrafos": [
                        "Cada bairro enviava avisos com capitalização diferente. Padronizar o texto facilita a leitura na central.",
                        "ARIA diz: 'Escolher o método certo deixa o código mais limpo do que montar tudo na mão.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'aviso = "rede estabilizada"\nprint(aviso.upper())',
                },
            ],
        },
    ],
}