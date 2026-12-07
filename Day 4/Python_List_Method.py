students = ["andi", "budi", "cinta", "doni"]
some_students = students[2:]
print(some_students)  # Output: ['cinta', 'doni']

students = ["andi", "budi", "cinta", "doni"]
some_students = students[0:3:1]
print(some_students)  # Output: ['andi', 'cinta']

favorite_movies = {"inception", "Insterstellar", "Spiderman: no way home", "insidious"}
favorite_movies.add("Hulk")
favorite_movies.update(["Black Panther"])
print(favorite_movies)  # Output: {'inception', 'Insterstellar', 'Spiderman: no way home', 'insidious', 'Hulk', 'Black Panther'}

student_data = {
    "name": "andi",
    "age": 20,
    "major": "Physics",
    "gpa": 3.2,
    "is_graduated": False,
}

student_data.update({"gpa": 3.5, "is_active": True})
student_data.setdefault("major", "Chemistry")
student_data.get("age")
student_data.keys()
student_data.values()
print(student_data)  # Output: {'name': 'andi', 'age': 20, 'major': 'Chemistry', 'gpa': 3.5, 'is_graduated': True, 'is_active': True}