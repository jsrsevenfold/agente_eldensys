"""Aba Loja: opções dos seletores de impressora (função pura, sem janela).

A montagem da aba com a impressora dos orçamentos é conferida em
``test_config_window_balanca.py``, que já abre a janela (uma por módulo).
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from agent.config_window import NO_PRINTER, NO_QUOTE_PRINTER, opcoes_de_impressora

NOMES = ["Argox OS-214", "EPSON TM-T20"]


def test_nenhuma_primeiro_e_as_impressoras_do_windows():
    assert opcoes_de_impressora(NOMES, "", NO_QUOTE_PRINTER) == [NO_QUOTE_PRINTER, *NOMES]
    assert opcoes_de_impressora(NOMES, "EPSON TM-T20", NO_QUOTE_PRINTER) == [
        NO_QUOTE_PRINTER,
        *NOMES,
    ]


def test_impressora_escolhida_que_sumiu_continua_na_lista():
    """Abrir e salvar a janela com a impressora desligada não apaga a escolha."""
    assert opcoes_de_impressora(NOMES, "Bematech Velha", NO_QUOTE_PRINTER) == [
        NO_QUOTE_PRINTER,
        *NOMES,
        "Bematech Velha",
    ]


def test_nenhuma_nao_entra_duas_vezes_e_cada_seletor_tem_a_sua():
    assert opcoes_de_impressora([], NO_PRINTER, NO_PRINTER) == [NO_PRINTER]
    assert NO_PRINTER != NO_QUOTE_PRINTER and "orçamentos" in NO_QUOTE_PRINTER
