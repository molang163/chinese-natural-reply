CREATE TABLE courses (id INTEGER PRIMARY KEY, title TEXT, teacher TEXT);
CREATE TABLE enrollments (id INTEGER PRIMARY KEY, student_no TEXT, student_name TEXT, class_name TEXT, course_id INTEGER, joined_at TEXT);
CREATE TABLE journals (id INTEGER PRIMARY KEY, student_no TEXT, week INTEGER, body TEXT);
