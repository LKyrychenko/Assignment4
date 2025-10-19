exam_results = [
{"student_name": "Анна", "score": 91},
{"student_name": "Богдан", "score": 58},
{"student_name": "Вікторія", "score": 75},
{"student_name": "Григорій", "score": 45}
]
passing_score = 60 # Прохідний бал
for student in exam_results:
    student_score = student["score"]
    if student_score >= passing_score:
        student["passed"] = True
        print(f"{student['student_name']}: {student_score} >= {passing_score} - Склав(ла)")
    else:
        student["passed"] = False
        print(f"{student['student_name']}: {student_score} < {passing_score} - Не склав(ла)")
for student in exam_results:
    print(f"Студент: {student['student_name']}, Бал: {student['score']}, Статус: {student['passed']}")