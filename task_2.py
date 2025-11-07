def get_cats_info(path):
    cats_list = []
    
    try:
        with open(path, 'r', encoding='utf-8') as file:
            for line in file:

                cleaned_line = line.strip()
                
                if not cleaned_line:
                    continue
                
                try:
                    parts = cleaned_line.split(',')
                    
                    if len(parts) != 3:
                        print(f"Попередження: Некоректний формат рядка (пропущено): '{cleaned_line}'")
                        continue
                    
                    cat_info = {
                        "id": parts[0],
                        "name": parts[1],
                        "age": parts[2]
                    }
                    
                    cats_list.append(cat_info)

                except Exception as e:
                    print(f"Помилка обробки рядка '{cleaned_line}': {e}")

        return cats_list

    except FileNotFoundError:
        print(f"Помилка: Файл за шляхом '{path}' не знайдено.")
        return []
    
    except IOError as e:
        print(f"Помилка читання файлу '{path}': {e}")
        return []



cats_info = get_cats_info("cats_file.txt")

if cats_info:
    print("\n--- Інформація про котів ---")
    import json
    print(json.dumps(cats_info, indent=4, ensure_ascii=False))

print("\n--- Тест на відсутній файл ---")
cats_info_nonexistent = get_cats_info("nonexistent_file.txt")
print(cats_info_nonexistent)