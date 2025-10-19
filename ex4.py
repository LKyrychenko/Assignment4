# Припустимо, це результат з попереднього завдання
processed_results = [
{'student_name': 'Анна', 'score': 91, 'passed': True},
{'student_name': 'Богдан', 'score': 58, 'passed': False},
{'student_name': 'Вікторія', 'score': 75, 'passed': True},
{'student_name': 'Григорій', 'score': 45, 'passed': False}
]
successful_students = []
for student in processed_results:
    if student["passed"] == True:
        successful_students.append(student)
print(successful_students)
num_passed = len(successful_students)
print(f"Кількість студентів, які склали іспит: {num_passed}")
if num_passed > 0:
    total_score = 0
    for student in successful_students:
        total_score += student["score"]
    average_score = total_score / num_passed
    print(f"Середній бал студентів, які склали іспит: {average_score}")
else:
    print("Ніхто з студентів не склав іспит, середній бал обчислити неможливо.")