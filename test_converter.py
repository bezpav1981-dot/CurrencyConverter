import unittest
from converter import convert_currency


class TestConverter(unittest.TestCase):
    
    def test_convert_positive(self):
        """Проверка успешной конвертации при корректных данных."""
        result, from_c, to_c = convert_currency("100", 'USD', 'RUB')
        self.assertIsInstance(result, float)
        self.assertEqual(from_c, 'USD')
        self.assertEqual(to_c, 'RUB')
        
    def test_comma_support(self):
        """Проверка поддержки ввода суммы через запятую."""
        result, _, _ = convert_currency("10,5", 'USD', 'EUR')
        self.assertGreater(result, 0)
        
    def test_invalid_currency_format(self):
        """Проверка кодов валют неверной длины или формата."""
        with self.assertRaises(ValueError):
            convert_currency("100", 'US', 'RUB') # Слишком короткий
        with self.assertRaises(ValueError):
            convert_currency("100", 'USD1', 'RUB') # С цифрой
            
    def test_same_currencies(self):
        """Проверка блокировки одинаковых валют."""
        with self.assertRaises(ValueError):
            convert_currency("100", 'USD', 'usd')
            
    def test_negative_and_zero_amount(self):
        """Проверка блокировки отрицательных сумм и нуля."""
        with self.assertRaises(ValueError):
            convert_currency("-50", 'USD', 'RUB')
        with self.assertRaises(ValueError):
            convert_currency("0", 'USD', 'RUB')
            
    def test_empty_and_spaces(self):
        """Проверка на пустые поля или отправку одних пробелов."""
        with self.assertRaises(ValueError):
            convert_currency("   ", 'USD', 'RUB')


if __name__ == '__main__':
    unittest.main()


# Вызов функции unittest.main() выполняет автоматический поиск и запуск всех тестов в текущем файле.

# 1. Сбор тестовых классов (Test Discovery)
#     Функция сканирует текущий скрипт и находит все классы, которые унаследованы от unittest.TestCase. 
#     В вашем примере это класс TestConverter.

# 2. Фильтрация тестовых методов
#     Внутри найденных классов ИИ ищет методы, названия которых начинаются со слова test_.
#     В вашем файле будут запущены три метода:test_convert_positivetest_invalid_currencytest_negative_amount
#     Любые другие методы класса (например, вспомогательные или не имеющие префикса test_) запущены не будут.

# 3. Выполнение и жизненный цикл тестов
#     Для каждого найденного тест-метода unittest.main() делает следующее:
#     Создает изолированный экземпляр класса TestConverter.
#     Вызывает метод setUp() (если он переопределен), чтобы подготовить окружение.
#     Выполняет сам тестовый метод (проверяет self.assert...).
#     Вызывает метод tearDown() (если он переопределен), чтобы очистить окружение.

# 4. Вывод отчета в консоль
#     После завершения проверок в консоль выводится стандартный отчет:
#     Символы прогресса: 
#         . (точка) — тест пройден успешно, F — тест провалился (AssertionError), 
#         E — в тесте возникла непредвиденная ошибка/исключение.
#         Итоговая статистика: общее количество запущенных тестов, затраченное время и финальный статус (OK или FAILED).

# 5. Завершение процесса: если все тесты прошли, скрипт завершает работу с кодом 0. Если хотя бы один тест упал, скрипт вернет код 1.