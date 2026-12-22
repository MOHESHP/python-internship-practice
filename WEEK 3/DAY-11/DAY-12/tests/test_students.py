def test_get_students(client):
    response = client.get("/students/")

    assert response.status_code == 200
    assert response.json() == []


def test_create_student(client):
    student_data = {
        "name": "Mohesh",
        "email": "mohesh_test@gmail.com",
        "age": 19,
        "course": "Python",
    }

    response = client.post("/students/", json=student_data)

    assert response.status_code == 200

    data = response.json()

    assert data["name"] == "Mohesh"
    assert data["email"] == "mohesh_test@gmail.com"
    assert data["age"] == 19
    assert data["course"] == "Python"


def test_list_students(client):
    student_data = {
        "name": "Rahul",
        "email": "rahul_test@gmail.com",
        "age": 21,
        "course": "FastAPI",
    }

    # Create a student first
    client.post("/students/", json=student_data)

    # Retrieve all students
    response = client.get("/students/")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["name"] == "Rahul"


def test_update_student(client):
    # First, create a student
    student_data = {
        "name": "Arun",
        "email": "arun_test@gmail.com",
        "age": 20,
        "course": "Python",
    }

    create_response = client.post("/students/", json=student_data)

    student_id = create_response.json()["id"]

    # Prepare updated details
    updated_data = {
        "name": "Arun Kumar",
        "email": "arun_test@gmail.com",
        "age": 21,
        "course": "Advanced FastAPI",
    }

    # Update the student
    response = client.put(f"/students/{student_id}", json=updated_data)

    assert response.status_code == 200
    assert response.json()["name"] == "Arun Kumar"
    assert response.json()["age"] == 21
    assert response.json()["course"] == "Advanced FastAPI"


def test_delete_student(client):
    # Create a student first
    student_data = {
        "name": "Karthik",
        "email": "karthik_test@gmail.com",
        "age": 19,
        "course": "Python",
    }

    create_response = client.post("/students/", json=student_data)

    student_id = create_response.json()["id"]

    # Delete the student
    response = client.delete(f"/students/{student_id}")

    assert response.status_code == 200

    # Verify that the student no longer exists
    get_response = client.get(f"/students/{student_id}")

    assert get_response.status_code == 404


def test_create_student_validation_error(client):
    invalid_data = {
        "name": "Test Student",
        "email": "test_invalid@gmail.com",
        # age is missing
        "course": "Python",
    }

    response = client.post("/students/", json=invalid_data)

    assert response.status_code == 422


def test_get_student_not_found(client):
    response = client.get("/students/9999")

    assert response.status_code == 404
