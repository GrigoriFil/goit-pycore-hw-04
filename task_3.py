import sys
from pathlib import Path
from colorama import init, Fore, Style

def display_directory_tree(directory_path: Path, prefix: str = ""):
    try:
        items = sorted(
            list(directory_path.iterdir()),
            key = lambda x: (x.is_file(), x.name.lower())
        )

    except PermissionError:
        print(f"{prefix}{Fore.RED}Помилка доступу до директорії {directory_path.name}{Style.RESET_ALL}")
        return
    except Exception as e:
        print(f"{prefix}{Fore.RED}Не вдалося прочитати директорію {directory_path.name}: {e}{Style.RESET_ALL}")
        return    

    markers = [ "┣ " ] * (len(items) - 1) + [ "┗ " ]

    for marker, item in zip(markers, items):
        if item.is_dir():
            print(f"{prefix}{marker}{Fore.BLUE}📂 {item.name}{Style.RESET_ALL}")

            new_prefix = prefix + ("┃ " if marker == "┣ " else "  ")

            display_directory_tree(item, new_prefix)

        else:
            print(f"{prefix}{marker}{Fore.GREEN}📜 {item.name}{Style.RESET_ALL}")    


def main():
    init(autoreset = True)

    if len(sys.argv) != 2:
        print(f"{Fore.RED}Помилка: Неправильне використання.")
        print(f"Використання: python {sys.argv[0]} <шлях_до_директорії>")
        sys.exit(1)

    directory_path = Path(sys.argv[1])

    if not directory_path.exists():
        print(f"{Fore.RED}Помилка: Шлях '{directory_path}' не існує.")              
        sys.exit(1) 

    if not directory_path.is_dir():
        print(f"{Fore.RED}Помилка: Шлях '{directory_path}' не є директорією.")
        sys.exit(1) 

    print(f"\n{Fore.YELLOW}📦 {directory_path.resolve().name}")
    display_directory_tree(directory_path)
    print("")

if __name__ == "__main__":
    main()    