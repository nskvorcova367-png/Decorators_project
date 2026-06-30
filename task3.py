from datetime import datetime


# Наш декоратор-логгер из Задачи №2
def logger(path):
    
    def __logger(old_function):
        
        def new_function(*args, **kwargs):
            result = old_function(*args, **kwargs)
            current_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            log_line = (
                f"[{current_time}] Функция: {old_function.__name__} | "
                f"Аргументы: args={args}, kwargs={kwargs} | "
                f"Результат: {result}\n"
            )
            with open(path, 'a', encoding='utf-8') as log_file:
                log_file.write(log_line)
            return result

        return new_function

    return __logger


# Применяем логгер к функции из предыдущего домашнего задания.
# Логи будут записываться в файл 'flat_generator.log'
@logger('flat_generator.log')
def flat_generator(list_of_lists):
    flat_list = []
    for sublist in list_of_lists:
        for item in sublist:
            flat_list.append(item)
    return flat_list


def main():
    # Наш тестовый список списков из прошлого задания
    nested_list = [
        ['a', 'b', 'c'],
        ['d', 'e', 'f', 'h', False],
        [1, 2, None]
    ]
    
    print("Запускаем плоский генератор...")
    # Вызываем задекорированную функцию
    result = flat_generator(nested_list)
    print("Результат работы:", result)
    print("Логи успешно записаны в файл 'flat_generator.log'!")


if __name__ == '__main__':
    main()
