import random
from datetime import datetime
from django.shortcuts import render


def index(request):
    days = [
        "Понедельник", "Вторник", "Среда",
        "Четверг", "Пятница", "Суббота", "Воскресенье"
    ]
    current_day = days[datetime.now().weekday()]

    quotes = [
        "И будет: всякий, кто призовёт имя Господне, спасётся",
        "Комната без книг подобна телу без души",
        "Искусство смывает пыль повседневности с души",
        "Ум, однажды расширивший свои границы, никогда не вернётся в прежние"
    ]

    random_quote = random.choice(quotes)

    context = {
        "current_day": current_day,
        "random_quote": random_quote
    }
    return render(request, "index.html", context)
