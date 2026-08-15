from converter import convert_currency

def main():
    
    print("=========================================")
    print("    Конвертер Валют (USD, EUR, RUB)      ")
    print("=========================================")
    
    while True:
        try:
            amount = input("\nВведите сумму для перевода: ")
            from_curr = input("Из какой валюты (например, USD): ")
            to_curr = input("В какую валюту (например, RUB): ")
            
            # Вызов функции конвертации
            result, final_from, final_to = convert_currency(amount, from_curr, to_curr)
            
            print("-----------------------------------------")
            print(f" Результат: {float(amount.replace(',', '.')):,} {final_from} = {result:,} {final_to}")
            print("-----------------------------------------")
            break # Выход из цикла при успешном выполнении
            
        except ValueError as ve:
            print(f"Ошибка ввода: {ve}")
            print("Пожалуйста, попробуйте ввести данные заново.")
        except Exception as e:
            print(f"Критическая ошибка: {e}")
            break

if __name__ == "__main__":
    main()
