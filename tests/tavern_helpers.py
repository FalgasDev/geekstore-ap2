def verificar_estrutura_produtos(response):

    dados = response.json()

    assert isinstance(dados, list)
    assert len(dados) > 0

    assert "nome" in dados[0]
    assert "preco" in dados[0]
    assert "estoque" in dados[0]
