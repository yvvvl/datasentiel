from uuid import uuid4

from fastapi.testclient import TestClient


def create_project(
    client: TestClient,
    name: str = "Customer Churn Analysis",
    description: str | None = "Project for churn dataset quality checks.",
) -> dict:
    response = client.post(
        "/api/v1/projects",
        json={
            "name": name,
            "description": description,
        },
    )

    assert response.status_code == 201
    return response.json()


def test_create_project(client: TestClient) -> None:
    data = create_project(client)

    assert data["name"] == "Customer Churn Analysis"
    assert data["description"] == "Project for churn dataset quality checks."
    assert "id" in data
    assert "created_at" in data
    assert "updated_at" in data


def test_list_projects(client: TestClient) -> None:
    created_project = create_project(client)

    response = client.get("/api/v1/projects")

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 1
    assert data[0]["id"] == created_project["id"]


def test_get_project_by_id(client: TestClient) -> None:
    created_project = create_project(client)

    response = client.get(f"/api/v1/projects/{created_project['id']}")

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == created_project["id"]
    assert data["name"] == created_project["name"]


def test_get_project_by_unknown_id_returns_404(client: TestClient) -> None:
    response = client.get(f"/api/v1/projects/{uuid4()}")

    assert response.status_code == 404


def test_update_project(client: TestClient) -> None:
    created_project = create_project(client)

    response = client.put(
        f"/api/v1/projects/{created_project['id']}",
        json={
            "name": "Updated Project",
            "description": "Updated description",
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == created_project["id"]
    assert data["name"] == "Updated Project"
    assert data["description"] == "Updated description"


def test_update_project_by_unknown_id_returns_404(client: TestClient) -> None:
    response = client.put(
        f"/api/v1/projects/{uuid4()}",
        json={
            "name": "Updated Project",
            "description": "Updated description",
        },
    )

    assert response.status_code == 404


def test_delete_project(client: TestClient) -> None:
    created_project = create_project(client)

    delete_response = client.delete(f"/api/v1/projects/{created_project['id']}")

    assert delete_response.status_code == 204
    assert delete_response.content == b""

    get_response = client.get(f"/api/v1/projects/{created_project['id']}")

    assert get_response.status_code == 404


def test_delete_project_by_unknown_id_returns_404(client: TestClient) -> None:
    response = client.delete(f"/api/v1/projects/{uuid4()}")

    assert response.status_code == 404


def test_create_project_with_blank_name_returns_422(client: TestClient) -> None:
    response = client.post(
        "/api/v1/projects",
        json={
            "name": "   ",
            "description": "Invalid project",
        },
    )

    assert response.status_code == 422
