def test_health_returns_200(client):
    response = client.get("/health")
    assert response.status_code == 200


def test_health_returns_environment(client):
    response = client.get("/health")
    data = response.get_json()
    assert "environment" in data
    assert data["environment"] is not None