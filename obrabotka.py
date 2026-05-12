import pandas as pd
import os

COLUMNS = [ "Участники гражданского оборота", "Тип операции", "Сумма операции", "Вид расчета", "Место оплаты", "Терминал оплаты",  "Дата оплаты", "Время оплаты", "Результат операции", "Cash-back", "Сумма cash-back"]  # структура таблицы

TYPES = { "Сумма операции": float, "Сумма cash-back": float }  # Ожидаемые типы данных

class AnalizCSV:
    def __init__(self, file_path):
        self.file_path = file_path

    def process(self):
        try:
            if not os.path.exists(self.file_path):   # Проверка существования файла
                raise FileNotFoundError( f"Файл не найден: {self.file_path}")

            df = pd.read_csv(self.file_path)  # Чтение CSV

            if df.empty:   # Проверка пустоты
                raise ValueError("Датафрейм пуст")

            errors = []

            if set(df.columns) != set(COLUMNS):
                errors.append(
                    "- Столбцы не совпадают с ожидаемыми.\n"
                    f"Ожидаемые: {COLUMNS}\n"
                    f"Фактические: {list(df.columns)}"
                )

            for column, tipe in TYPES.items():     # Проверка типов данных
                if column in df.columns:
                    try:
                        df[column] = df[column].astype(tipe)
                    except Exception:
                        errors.append(
                            f"- Ошибка типа данных в '{column}'. "
                            f"Ожидается: float, фактически: {df[column].dtype}"
                        )

            if errors:
                raise TypeError(
                    "Структура датафрейма НЕ соответствует ожидаемой:\n" + "\n".join(errors))

            print("Чтение датафрейма завершено успешно.")
            return df

        except FileNotFoundError as e:
            print(f"Возникла следующая ошибка: {e}")
        except ValueError as e:
            print(f"Возникла следующая ошибка: {e}")
        except TypeError as e:
            print(e)


