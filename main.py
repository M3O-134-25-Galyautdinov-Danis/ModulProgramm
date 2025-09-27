import numpy as np
from calculations import functions
from visualization import plot_graph, print_table

def main():
    # Ввод параметров
    a = float(input("Введите начало диапазона a: "))
    b = float(input("Введите конец диапазона b: "))
    step = float(input("Введите шаг: "))

    print("\nДоступные функции:")
    for key, (name, _) in functions.items():
        print(f"{key}. {name}")
    choice = int(input("Выберите функцию (1-5): "))

    if choice not in functions:
        print("Неверный выбор функции!")
        return

    func_name, func = functions[choice]

    # Формирование данных
    x = np.arange(a, b, step)
    y = func(x)

    # Вывод таблицы
    print("\nТаблица значений:")
    print_table(x, y)

    # Построение графика
    plot_graph(x, y, func_name)

if __name__ == "__main__":
    main()
