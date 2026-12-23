# Student Management REST API — Design Note (Day 6)

## Base URL

```text
http://127.0.0.1:8000
```

## Resources & Endpoints

### Health

| Method | Path | Description | Success | Errors |
|---|---|---|---|---|
| `GET` | `/health` | Check whether the API is running | `200 OK` | — |

### Students

| Method | Path | Description | Success | Errors |
|---|---|---|---|---|
| `POST` | `/students/` | Create a new student | `201 Created` | `409 Conflict`, `422 Unprocessable Entity` |
| `GET` | `/students/` | List all students | `200 OK` | — |
| `GET` | `/students/{student_id}` | Retrieve a single student by ID | `200 OK` | `404 Not Found` |
| `PUT` | `/students/{student_id}` | Replace a student's details | `200 OK` | `404 Not Found`, `409 Conflict`, `422 Unprocessable Entity` |
| `DELETE` | `/students/{student_id}` | Delete a student by ID | `200 OK` | `404 Not Found` |
| `POST` | `/students/{student_id}/courses/{course_id}` | Enroll a student in a course | `200 OK` | `404 Not Found`, `409 Conflict` |
| `GET` | `/students/{student_id}/courses` | List all courses a student is enrolled in | `200 OK` | `404 Not Found` |

#### Sample Request (`POST /students/`)

```json
{
  "name": "Arun",
  "email": "arun@example.com",
  "age": 20,
  "course": "Python"
}
```

#### Sample Response (`201 Created`)

```json
{
  "id": 1,
  "name": "Arun",
  "email": "arun@example.com",
  "age": 20,
  "course": "Python",
  "phone": null
}
```

### Courses

| Method | Path | Description | Success | Errors |
|---|---|---|---|---|
| `POST` | `/courses/` | Create a new course | `201 Created` | `409 Conflict`, `422 Unprocessable Entity` |
| `GET` | `/courses/` | List all courses | `200 OK` | — |
| `POST` | `/courses/enroll` | Enroll a student in a course via JSON body | `200 OK` | `404 Not Found`, `409 Conflict`, `422 Unprocessable Entity` |

#### Sample Request (`POST /courses/`)

```json
{
  "course_name": "FastAPI"
}
```

#### Sample Response (`201 Created`)

```json
{
  "id": 1,
  "course_name": "FastAPI"
}
```

### Authentication & Protected Routes

| Method | Path | Description | Success | Errors |
|---|---|---|---|---|
| `POST` | `/auth/register` | Register a new user account | `201 Created` | `409 Conflict`, `422 Unprocessable Entity` |
| `POST` | `/auth/login` | Authenticate with username/password (OAuth2 form) and return JWT | `200 OK` | `401 Unauthorized` |
| `GET` | `/protected/profile` | Access authenticated user profile | `200 OK` | `401 Unauthorized` |
| `GET` | `/protected/admin` | Access admin-only endpoint | `200 OK` | `401 Unauthorized`, `403 Forbidden` |

#### Sample Response (`POST /auth/login` — `200 OK`)

```json
{
  "access_token": "<jwt-token>",
  "token_type": "bearer"
}
```

## Common HTTP Status Codes

- `200 OK`: Successful read, update, delete, or action.
- `201 Created`: Resource successfully created.
- `401 Unauthorized`: Missing or invalid credentials / bearer token.
- `403 Forbidden`: Authenticated, but lacking required role/permission.
- `404 Not Found`: Requested resource does not exist.
- `409 Conflict`: Duplicate unique field (e.g., email, username, course name, or enrollment).
- `422 Unprocessable Entity`: Request body or parameter failed Pydantic validation.
- `500 Internal Server Error`: Unexpected server error (stack traces hidden from clients).
