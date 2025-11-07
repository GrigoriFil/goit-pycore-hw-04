def total_salary(path):
    try:
        total_salary = 0
        developer_count = 0

        with open(path, 'r', encoding = 'utf-8') as file:
            for line in file:
                cleaned_line = line.strip()

                if not cleaned_line:
                    continue

                try:
                    parts = cleaned_line.split(',')

                    if len(parts) != 2:
                        print(f"Попередження: Некоректний формат рядка (пропущено): '{cleaned_line}'")
                        continue

                    salary = float(parts[1])

                    total_salary += salary
                    developer_count += 1

                except ValueError:
                    print(f"Попередження: Некоректне значення зарплати (пропущено): '{cleaned_line}'") 

                except IndexError:
                    print(f"Попередження: Неповні дані в рядку (пропущено): '{cleaned_line}'")     

        if developer_count == 0:
            print("Попередження: Не знайдено жодного коректного запису про зарплату.")
            return (0, 0)              
        
        average_salary = total_salary / developer_count

        return (total_salary, average_salary)
    
    except FileNotFoundError:
        print(f"Помилка: Файл за шляхом '{path}' не знайдено.")
        return (0, 0)
    
    except IOError as e:
        print(f"Помилка читання файлу '{path}': {e}")
        return (0, 0)
    
    except Exception as e:
        print(f"Виникла несподівана помилка: {e}")
        return (0, 0)
    


total, average = total_salary("salary_file.txt")

print("--- Результат обробки 'salary_file.txt' ---")
print(f"Загальна сума заробітної плати: {total}")
print(f"Середня заробітна плата: {average}")

print("\n" + "="*30 + "\n")

total_nonexistent, average_nonexistent = total_salary("nonexistent_file.txt")

print("--- Результат обробки 'nonexistent_file.txt' ---")
print(f"Загальна сума заробітної плати: {total_nonexistent}")
print(f"Середня заробітна плата: {average_nonexistent}")