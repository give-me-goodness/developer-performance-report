# Отчёт по эффективности работы разработчиков

Проект представляет собой скрипт для чтения CSV‑файлов и генерации отчётов об эффективности сотрудников. Реализован отчёт — performance, вычисляющий среднее значение поля performance по каждой должности разработчика.

### Пример запуска:

> python main.py --files data.csv --report performance

### Пример вывода:

> №  position              performance
> 
> 1  DevOps Engineer               4.9
> 
> 2  Backend Developer             4.8
>
> 3  Frontend Developer            4.7
> 
> 4  Data Scientist                4.6
> 
> 5  QA Engineer                   4.5


### Добавление нового отчёта

Чтобы добавить новый отчёт:

1. Создайте класс отчёта в каталоге **reports/**, унаследованный от **BaseReport**.

2. Реализуйте методы **calculate_report()** и **table()**.

3. Зарегистрируйте отчёт в constants.py, добавив его в словарь **AVAILABLE_REPORTS**.

После этого отчёт автоматически станет доступен в CLI через аргумент **--report**.


### Скриншот запуска скрпита:
![alt text](image.png)
