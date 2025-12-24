
student = {
    "name": "გიორგი",
    "age": 20,
    "major": "ფიზიკა",
    "grade": "B"
}

student.update({"age": 21, "university": ""})

student.pop("grade")

student["major"] = "მათემატიკა"

print(student)
