import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

charts = Path("charts")
charts.mkdir(exist_ok=True)

days = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
visitors = [42, 55, 61, 58, 76, 33, 18]
ploskost,grafick = plt.subplots()
grafick.plot(days,visitors,marker="o",color="pink",markersize=12)
grafick.set_title("посещение библиотеки за неделю")
grafick.set_xlabel("кол-во посетителей")
grafick.set_ylabel("кол-во посетителей")
grafick.grid(True)
ploskost.savefig(charts/"01_library.png")



courses = ["Python", "Английский", "Дизайн", "Робототехника"]
students = [34, 21, 17, 28]
ploskost,grafick = plt.subplots()
bars=grafick.bar(courses,students)
grafick.bar_label(bars)
grafick.set_title("Запись на факультативы")
grafick.set_xlabel("факльтатив")
grafick.set_ylabel("студенты")
grafick.grid(True)
ploskost.savefig(charts/"02_library.png")


travel_minutes = np.array([
    8, 10, 12, 12, 14, 15, 15, 16, 17, 18,
    18, 19, 20, 20, 21, 22, 23, 24, 25, 26,
    28, 30, 32, 35, 37, 40, 42, 45, 48, 52
])
ploskost,grafick = plt.subplots()
grafick.hist(travel_minutes, bins=6)
grafick.set_title("Время на дорогу до университета")
grafick.set_xlabel("Время, мин")
grafick.set_ylabel("Число студентов")
grafick.grid(True, axis="y")
ploskost.savefig(charts / "03_travel_time.png")
plt.show()



study_hours = [1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 6]
test_score = [42, 47, 51, 56, 58, 64, 67, 71, 74, 81]
ploskost,grafick = plt.subplots()
grafick.scatter(study_hours, test_score, s=70, alpha=0.7)
grafick.set_title("Подготовка и результат теста")
grafick.set_xlabel("Подготовка, часы")
grafick.set_ylabel("Баллы")
ploskost.savefig(charts / "04_study_score.png")
plt.show()



ploskost,graficki = plt.subplots(1, 2, figsize=(12, 4))
graficki[0].plot(days, visitors, marker="o")
graficki[0].set_title("Посещения библиотеки за неделю")
graficki[0].set_xlabel("День недели")
graficki[0].set_ylabel("Посетители, чел.")
graficki[0].grid(True)
bars = graficki[1].bar(courses, students)
graficki[1].bar_label(bars)
graficki[1].set_title("Запись на факультативы")
graficki[1].set_xlabel("Факультатив")
graficki[1].set_ylabel("Студенты, чел.")
graficki[1].set_ylim(0, 40)
ploskost.suptitle("Данные студенческого кампуса")
ploskost.tight_layout()
ploskost.savefig(charts / "05_two_panels.png")
plt.show()





