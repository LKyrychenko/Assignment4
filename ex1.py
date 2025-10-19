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

