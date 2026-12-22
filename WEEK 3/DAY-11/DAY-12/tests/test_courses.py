def test_create_course(client):
    response = client.post(
        "/courses/",
        json={"course_name": "Python"},
    )

    assert response.status_code == 200
    assert response.json()["course_name"] == "Python"


def test_list_courses(client):
    client.post(
        "/courses/",
        json={"course_name": "Python"},
    )

    response = client.get("/courses/")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_create_duplicate_course(client):
    client.post(
        "/courses/",
        json={"course_name": "Python"},
    )

    response = client.post(
        "/courses/",
        json={"course_name": "Python"},
    )

    assert response.status_code == 409


def test_enroll_student(client):
    student_response = client.post(
        "/students/",
        json={
            "name": "Arun",
            "email": "arun@example.com",
            "age": 20,
            "course": "Computer Science",
        },
    )

    course_response = client.post(
        "/courses/",
        json={"course_name": "Python"},
    )

    student_id = student_response.json()["id"]
    course_id = course_response.json()["id"]

    response = client.post(
        "/courses/enroll",
        json={
            "student_id": student_id,
            "course_id": course_id,
        },
    )

    assert response.status_code == 200
    assert response.json()["message"] == "Student enrolled successfully"


def test_enroll_nonexistent_student(client):
    course_response = client.post(
        "/courses/",
        json={"course_name": "Python"},
    )

    response = client.post(
        "/courses/enroll",
        json={
            "student_id": 999,
            "course_id": course_response.json()["id"],
        },
    )

    assert response.status_code == 404
