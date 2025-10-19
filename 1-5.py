# Вправа 1
book_profile = {
    "title": "Основи програмування",
    "author": "Іван Петренко",
    "year": 2023,
    "publisher_info": {
        "name": "Наукова думка",
        "city": "Київ"
    }
}
book_title = book_profile["title"]
book_author = book_profile["author"]
publisher_name = book_profile["publisher_info"]["name"]
city_of_publication = book_profile["publisher_info"]["city"]
sentence = f"Книга \"{book_title}\" автора {book_author} була видана у місті {city_of_publication}."
print(f"Назва: {book_title}", f"Автор: {book_author}")
print(f"Видавництво: {publisher_name}")
print(sentence)
if "year" in book_profile:
    print(f"Рік видання: {book_profile['year']}")
else:
    print("Рік видання невідомий")

# Вправа 2
deposit_account = {
    "client_id": "C1025",
    "balance": 5000.0,
"currency": "UAH",
"interest_rate": 0.08, # 8% річних
"is_active": True
}
amount= deposit_account["balance"] * deposit_account["interest_rate"]
deposit_account["balance"] += amount
deposit_account["last_update_type"] = "interest accrual"
deposit_account["is_active"] = False
print(deposit_account)
for key, value in deposit_account.items():
    print(f"{key}: {value}")

# Вправа 3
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

# Вправа 4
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

# Вправа 5
sales_data = [
{"product": "Смартфон", "category": "Електроніка",
"quantity": 1, "price": 15000},
{"product": "Книга 'Python для всіх'", "category":
"Книги", "quantity": 2, "price": 700},
{"product": "Навушники", "category": "Електроніка",
"quantity": 2, "price": 2500},
{"product": "Чайник", "category": "Побутова техніка",
"quantity": 1, "price": 1200},
{"product": "Книга 'Алгоритми'", "category": "Книги",
"quantity": 1, "price": 900},
{"product": "Ноутбук", "category": "Електроніка",
"quantity": 1, "price": 32000}
]
category_report = {}
for transaction in sales_data:
    category = transaction["category"]
    quantity = transaction["quantity"]
    price = transaction["price"]
    transaction_revenue = quantity * price
    if category not in category_report:
        category_report[category] = {
            'total_revenue': 0,
            'total_items_sold': 0
        }
    category_report[category]['total_revenue'] += transaction_revenue
    category_report[category]['total_items_sold'] += quantity
print("{")
for category, data in category_report.items():
    print(f"  '{category}': {{")
    print(f"    'total_revenue': {data['total_revenue']},")
    print(f"    'total_items_sold': {data['total_items_sold']}")
    if category == list(category_report.keys())[-1]:
        print("  }")
    else:
        print("  },")
print("}")