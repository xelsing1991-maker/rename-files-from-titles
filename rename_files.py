import os
import re

# Путь к папке с видео файлами
video_folder = "videos"
# Путь к файлу с заголовками
keywords_file = "titles.txt"

def sanitize_filename(filename):
    # Замена недопустимых символов на подчеркивание
    return re.sub(r'[<>:"/\\|?*]', '_', filename)

def get_next_title(keywords_file):
    with open(keywords_file, 'r', encoding='utf-8') as file:
        lines = file.readlines()

    if not lines:
        print("Заголовки закончились!")
        return None

    # Берем первый заголовок
    title = lines[0].strip()

    # Перезаписываем файл без первого заголовка
    with open(keywords_file, 'w', encoding='utf-8') as file:
        file.writelines(lines[1:])

    return title

def rename_files_in_folder(video_folder, keywords_file):
    for filename in os.listdir(video_folder):
        file_path = os.path.join(video_folder, filename)

        if os.path.isfile(file_path):
            # Получаем новый заголовок
            new_title = get_next_title(keywords_file)

            if new_title:
                # Очистка заголовка от недопустимых символов
                sanitized_title = sanitize_filename(new_title)

                # Создаем новый путь с новым именем файла
                new_filename = f"{sanitized_title}{os.path.splitext(filename)[1]}"
                new_file_path = os.path.join(video_folder, new_filename)

                # Переименовываем файл
                os.rename(file_path, new_file_path)
                print(f"Файл {filename} переименован в {new_filename}")
            else:
                print("Все файлы переименованы.")
                break

if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description='Переименование по списку заголовков')
    parser.add_argument('folder')
    parser.add_argument('titles')
    args = parser.parse_args()
    rename_files_in_folder(args.folder, args.titles)
