# Импортируем библиотеку subprocess

import subprocess

def git_config_list():
    # создаем переменную result и выполняем команду
    result = subprocess.run(
        ["git", "config", "--global", "--list"],  # команда git
        capture_output=True,  # сохраняем вывод
        text=True             # декодируем в текст
    )
    # выводим результат в консоль
    print(result.stdout)

    
# вызываем git_config_list()
git_config_list()
