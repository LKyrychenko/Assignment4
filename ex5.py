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