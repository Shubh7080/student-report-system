data = [
    {
        "name": "Shubh",
        "marks": {"math": 85, "eng": 78},
        "skills": ["python", "sql"]
    },
    {
        "name": "Rahul",
        "marks": {"math": 45, "eng": 60},
        "skills": ["excel"]
    },
    {
        "name": "Amit",
        "marks": {"math": 70, "eng": 40},
        "skills": ["sql"]
    }
]


def get_topper_student(data):
    first = data[0]
    max_avg = first["marks"]["math"] and first["marks"]["eng"]/2
    topper = {
    "name": first["name"],
    "math": first["marks"]["math"],
    "eng": first["marks"]["eng"],
    "avg": max_avg
    }
    for student in data:
        marks_math = student["marks"]["math"]
        marks_eng = student["marks"]["eng"]
        avg = (marks_math + marks_eng) / 2
        if avg > max_avg:
            max_avg = avg
            topper = {"name": student["name"],"math": student["marks"]["math"],"eng": student["marks"]["eng"],"avg": (marks_math + marks_eng) / 2}

    return topper
output = get_topper_student(data)
print(output)

