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

    assert response.status_code == 201

    data = response.json()

    assert data["name"] == "Mohesh"
    assert data["email"] == "mohesh_test@gmail.com"
    assert data["age"] == 19
    assert data["course"] == "Python"
    assert data["phone"] is None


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


def test_create_duplicate_student_email(client):
    student_data = {
        "name": "Mohesh",
        "email": "duplicate@example.com",
        "age": 19,
        "course": "Python",
    }

    first_response = client.post("/students/", json=student_data)
    assert first_response.status_code == 201

    second_response = client.post("/students/", json=student_data)
    assert second_response.status_code == 409


def test_get_student_courses(client):
    student_response = client.post(
        "/students/",
        json={
            "name": "Priya",
            "email": "priya@example.com",
            "age": 20,
            "course": "FastAPI",
        },
    )
    course_response = client.post("/courses/", json={"course_name": "FastAPI"})

    student_id = student_response.json()["id"]
    course_id = course_response.json()["id"]

    enroll_response = client.post(f"/students/{student_id}/courses/{course_id}")
    assert enroll_response.status_code == 200

    courses_response = client.get(f"/students/{student_id}/courses")
    assert courses_response.status_code == 200
    data = courses_response.json()
    assert data["student_id"] == student_id
    assert len(data["courses"]) == 1
    assert data["courses"][0]["course_name"] == "FastAPI"


def test_health_check(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"
