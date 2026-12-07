"""Testes do cadastro.py (sem a API: uma API falsa responde e registra as chamadas).

    python -m unittest discover -s interface/banco_central
"""

import unittest

from cadastro import ErroCadastro, garantir_pulseira


class ApiFalsa:
    """Responde por (método, caminho) e guarda cada chamada; o que não foi previsto dá 500."""

    def __init__(self, respostas):
        self.respostas = respostas
        self.chamadas = []

    def chamar(self, metodo, caminho, corpo=None):
        self.chamadas.append((metodo, caminho, corpo))
        return self.respostas.get((metodo, caminho), (500, {"erro": "inesperado"}))

    def escritas(self):
        return [(m, c, b) for m, c, b in self.chamadas if m != "GET"]


ILPIS = (200, [{"id_ilpi": 1, "site": "butanta"}, {"id_ilpi": 4, "site": "vila_sonia"}])
RESIDENTES = (200, [
    {"id_idoso": 1, "nome": "Ana", "quarto": "quarto101", "id_pulseira": "a1b2c3"},
    {"id_idoso": 2, "nome": "Bia", "quarto": "quarto101", "id_pulseira": "b2c3d4"},
    {"id_idoso": 3, "nome": "Caio", "quarto": "quarto102", "id_pulseira": "d4e5f6"},
])


def garantir(api, real="471180"):
    return garantir_pulseira(api, real, "butanta", "quarto101", "b2c3d4")


class TestGarantirPulseira(unittest.TestCase):
    def test_cadastra_e_toma_o_residente_da_ficticia(self):
        api = ApiFalsa({
            ("GET", "/pulseiras/471180"): (404, {"erro": "não encontrada"}),
            ("POST", "/pulseiras"): (201, {"id_pulseira": "471180", "id_idoso": None}),
            ("GET", "/ilpis"): ILPIS,
            ("GET", "/ilpis/1/idosos"): RESIDENTES,
            ("PUT", "/pulseiras/b2c3d4"): (200, {}),
            ("PUT", "/pulseiras/471180"): (200, {}),
        })
        self.assertIn("vinculada a Bia", garantir(api))
        self.assertEqual(api.escritas(), [
            ("POST", "/pulseiras", {"id_pulseira": "471180"}),
            ("PUT", "/pulseiras/b2c3d4", {"id_idoso": None}),          # a fictícia volta à reserva antes
            ("PUT", "/pulseiras/471180", {"id_idoso": 2}),
        ])

    def test_ja_vinculada_nao_muda_nada(self):
        api = ApiFalsa({("GET", "/pulseiras/471180"): (200, {"id_pulseira": "471180", "id_idoso": 2})})
        self.assertIn("já vinculada", garantir(api))
        self.assertEqual(api.escritas(), [])

    def test_cadastrada_sem_dono_usa_um_residente_sem_pulseira(self):
        residentes = (200, [{"id_idoso": 1, "nome": "Ana", "quarto": "quarto101", "id_pulseira": "a1b2c3"},
                            {"id_idoso": 5, "nome": "Edu", "quarto": "quarto101", "id_pulseira": None}])
        api = ApiFalsa({
            ("GET", "/pulseiras/471180"): (200, {"id_pulseira": "471180", "id_idoso": None}),
            ("GET", "/ilpis"): ILPIS,
            ("GET", "/ilpis/1/idosos"): residentes,
            ("PUT", "/pulseiras/471180"): (200, {}),
        })
        self.assertIn("vinculada a Edu", garantir(api))
        self.assertEqual(api.escritas(), [("PUT", "/pulseiras/471180", {"id_idoso": 5})])

    def test_quarto_sem_residente_livre_vira_erro(self):
        residentes = (200, [{"id_idoso": 1, "nome": "Ana", "quarto": "quarto101", "id_pulseira": "a1b2c3"}])
        api = ApiFalsa({
            ("GET", "/pulseiras/471180"): (404, {}),
            ("POST", "/pulseiras"): (201, {}),
            ("GET", "/ilpis"): ILPIS,
            ("GET", "/ilpis/1/idosos"): residentes,
        })
        with self.assertRaisesRegex(ErroCadastro, "nenhum residente"):
            garantir(api)

    def test_mac_invalido_nao_chama_a_api(self):
        for real in ("47118", "47118G", "ABCDEF", ""):
            with self.subTest(real=real):
                api = ApiFalsa({})
                with self.assertRaises(ErroCadastro):
                    garantir(api, real)
                self.assertEqual(api.chamadas, [])

    def test_chave_recusada_vira_erro(self):
        api = ApiFalsa({("GET", "/pulseiras/471180"): (401, {"erro": "chave de API ausente ou inválida"})})
        with self.assertRaisesRegex(ErroCadastro, "401"):
            garantir(api)

    def test_ilpi_desconhecida_vira_erro(self):
        api = ApiFalsa({
            ("GET", "/pulseiras/471180"): (200, {"id_idoso": None}),
            ("GET", "/ilpis"): (200, [{"id_ilpi": 4, "site": "vila_sonia"}]),
        })
        with self.assertRaisesRegex(ErroCadastro, "butanta"):
            garantir(api)


if __name__ == "__main__":
    unittest.main()
