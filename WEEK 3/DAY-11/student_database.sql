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