-- Create Students table
CREATE TABLE students (
    student_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    age INTEGER NOT NULL,
    email TEXT UNIQUE NOT NULL
);

-- Create Courses table
CREATE TABLE courses (
    course_id INTEGER PRIMARY KEY,
    course_name TEXT NOT NULL,
    duration INTEGER
);

-- Create Enrollments table
CREATE TABLE enrollments (
    enrollment_id INTEGER PRIMARY KEY,
    student_id INTEGER NOT NULL,
    course_id INTEGER NOT NULL,

    FOREIGN KEY (student_id) REFERENCES students(student_id),
    FOREIGN KEY (course_id) REFERENCES courses(course_id),

    UNIQUE (student_id, course_id)
);

-- Insert students
INSERT INTO students (student_id, name, age, email)
VALUES
(1, 'Arun', 20, 'arun@example.com'),
(2, 'Rahul', 21, 'rahul@example.com'),
(3, 'Karthik', 19, 'karthik@example.com');

-- Insert courses
INSERT INTO courses (course_id, course_name, duration)
VALUES
(101, 'Python', 30),
(102, 'Java', 45),
(103, 'FastAPI', 20);

-- Insert enrollments
INSERT INTO enrollments (enrollment_id, student_id, course_id)
VALUES
(1, 1, 101),
(2, 1, 103),
(3, 2, 102),
(4, 2, 103),
(5, 3, 101);


-- Practice queries (SELECT, WHERE, ORDER BY, JOIN)
-- How foreign keys work here:
-- `enrollments.student_id` references `students.student_id`, and
-- `enrollments.course_id` references `courses.course_id`. This junction table
-- models the many-to-many relationship between students and courses while
-- preventing orphaned records and duplicate enrollments.

-- 1. Select all students ordered by age descending
SELECT student_id, name, age, email
FROM students
ORDER BY age DESC;

-- 2. Filter students older than 19
SELECT student_id, name, age
FROM students
WHERE age > 19
ORDER BY name ASC;

-- 3. Join students, enrollments, and courses to list each student's courses
SELECT
    s.student_id,
    s.name AS student_name,
    c.course_id,
    c.course_name,
    c.duration
FROM students s
INNER JOIN enrollments e ON s.student_id = e.student_id
INNER JOIN courses c ON c.course_id = e.course_id
ORDER BY s.name ASC, c.course_name ASC;

-- 4. Find all students enrolled in 'FastAPI'
SELECT s.name, s.email
FROM students s
INNER JOIN enrollments e ON s.student_id = e.student_id
INNER JOIN courses c ON c.course_id = e.course_id
WHERE c.course_name = 'FastAPI';
