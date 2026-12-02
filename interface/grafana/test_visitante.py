"""Testes do visitante.py (sem Grafana: uma API falsa responde e registra as chamadas).

    python -m unittest discover -s interface/grafana
"""

import unittest

from visitante import ErroVisitante, esperar, garantir_visitante


class ApiFalsa:
    """Responde por (método, caminho) e guarda cada chamada; o que não foi previsto dá 500."""

    def __init__(self, respostas):
        self.respostas = respostas
        self.chamadas = []

    def chamar(self, metodo, caminho, corpo=None):
        self.chamadas.append((metodo, caminho, corpo))
        resposta = self.respostas.get((metodo, caminho), (500, {"message": "inesperado"}))
        if isinstance(resposta, list):          # respostas em sequência
            return resposta.pop(0)
        return resposta

    def metodos(self):
        return [(m, c) for m, c, _ in self.chamadas]


LOOKUP = ("GET", "/api/users/lookup?loginOrEmail=visitante")


class TestGarantirVisitante(unittest.TestCase):
    def test_cria_quando_nao_existe(self):
        api = ApiFalsa({
            LOOKUP: (404, {"message": "user not found"}),
            ("POST", "/api/admin/users"): (200, {"id": 7, "message": "User created"}),
            ("PATCH", "/api/org/users/7"): (200, {}),
        })
        self.assertEqual(garantir_visitante(api, "visitante", "visitante", "admin"), "criado")
        _, _, corpo = api.chamadas[1]
        self.assertEqual(corpo["login"], "visitante")
        self.assertEqual(corpo["password"], "visitante")
        self.assertEqual(api.chamadas[2], ("PATCH", "/api/org/users/7", {"role": "Viewer"}))

    def test_atualiza_senha_e_papel_quando_existe(self):
        api = ApiFalsa({
            LOOKUP: (200, {"id": 3, "login": "visitante"}),
            ("PUT", "/api/admin/users/3/password"): (200, {}),
            ("PATCH", "/api/org/users/3"): (200, {}),
        })
        self.assertEqual(garantir_visitante(api, "visitante", "nova", "admin"), "atualizado")
        self.assertNotIn(("POST", "/api/admin/users"), api.metodos())
        self.assertEqual(api.chamadas[1][2], {"password": "nova"})
        self.assertEqual(api.chamadas[2][2], {"role": "Viewer"})

    def test_volta_para_a_organizacao_se_saiu_dela(self):
        api = ApiFalsa({
            LOOKUP: (200, {"id": 3}),
            ("PUT", "/api/admin/users/3/password"): (200, {}),
            ("PATCH", "/api/org/users/3"): (404, {"message": "user not found"}),
            ("POST", "/api/org/users"): (200, {}),
        })
        self.assertEqual(garantir_visitante(api, "visitante", "visitante", "admin"), "atualizado")
        self.assertEqual(api.chamadas[-1], ("POST", "/api/org/users", {"loginOrEmail": "visitante", "role": "Viewer"}))

    def test_nunca_mexe_no_admin(self):
        api = ApiFalsa({})
        with self.assertRaises(ErroVisitante):
            garantir_visitante(api, "admin", "visitante", "admin")
        self.assertEqual(api.chamadas, [])

    def test_senha_vazia_e_recusada(self):
        api = ApiFalsa({})
        with self.assertRaises(ErroVisitante):
            garantir_visitante(api, "visitante", "", "admin")
        self.assertEqual(api.chamadas, [])

    def test_criacao_recusada_vira_erro(self):
        api = ApiFalsa({
            LOOKUP: (404, {}),
            ("POST", "/api/admin/users"): (412, {"message": "password is too short"}),
        })
        with self.assertRaisesRegex(ErroVisitante, "too short"):
            garantir_visitante(api, "visitante", "abc", "admin")

    def test_admin_com_senha_errada_vira_erro(self):
        api = ApiFalsa({LOOKUP: (401, {"message": "invalid username or password"})})
        with self.assertRaisesRegex(ErroVisitante, "401"):
            garantir_visitante(api, "visitante", "visitante", "admin")


class TestEsperar(unittest.TestCase):
    def relogio(self, passos):
        tempos = iter(passos)
        return lambda: next(tempos)

    def test_espera_o_grafana_subir(self):
        api = ApiFalsa({("GET", "/api/health"): [(502, {}), (503, {}), (200, {"database": "ok"})]})
        dormidas = []
        self.assertTrue(esperar(api, limite_s=60, dormir=dormidas.append, relogio=self.relogio([0, 2, 4, 6])))
        self.assertEqual(len(dormidas), 2)

    def test_conexao_recusada_conta_como_ainda_subindo(self):
        class Recusa(ApiFalsa):
            def __init__(self):
                super().__init__({})
                self.vezes = 0

            def chamar(self, metodo, caminho, corpo=None):
                self.vezes += 1
                if self.vezes < 3:
                    raise ConnectionRefusedError()
                return 200, {}

        self.assertTrue(esperar(Recusa(), limite_s=60, dormir=lambda s: None, relogio=self.relogio([0, 1, 2, 3])))

    def test_desiste_no_limite(self):
        api = ApiFalsa({("GET", "/api/health"): (502, {})})
        self.assertFalse(esperar(api, limite_s=5, dormir=lambda s: None, relogio=self.relogio(range(0, 100, 2))))


if __name__ == "__main__":
    unittest.main()
