import pydirectinput
import time

def hold_f(seconds):
    """Зажимает клавишу F в течение заданного количества секунд."""
    pydirectinput.keyDown('f')
    time.sleep(seconds)
    pydirectinput.keyUp('f')


def press_f():
    """Нажимает клавишу F один раз."""
    pydirectinput.press('f')


# --- 1. Ctrl + Shift + Esc (Открытие Диспетчера задач) ---
pydirectinput.keyDown('ctrl')
pydirectinput.keyDown('shift')
pydirectinput.press('esc')
pydirectinput.keyUp('shift')
pydirectinput.keyUp('ctrl')

# Ждем, пока Диспетчер задач откроется.
# Если компьютер медленный, увеличьте это время (например, до 3 или 5).
# time.sleep(2.0)
#
#
#
#
# # --- 2. Alt (Активация меню) ---
# pydirectinput.press('alt')
# time.sleep(0.5)
#
# # --- 3. Enter (Открытие меню "Файл") ---
# pydirectinput.press('enter')
# time.sleep(0.5)
#
# # --- 4. Enter (Выбор пункта "Запустить новую задачу") ---
# pydirectinput.press('enter')
#
# # Ждем открытия окна "Создание задачи"
# time.sleep(1.0)

# # --- 5. Ctrl + V (Вставка команды из буфера обмена) ---
# pydirectinput.keyDown('ctrl')
# pydirectinput.press('v')
# pydirectinput.keyUp('ctrl')
# time.sleep(0.5)
#
# # --- 6. Tab (Переход на чекбокс прав администратора) ---
# pydirectinput.press('tab')
# time.sleep(0.2)
#
# # --- 7. Space (Отметка чекбокса) ---
# pydirectinput.press('space')
# time.sleep(0.5)



# # --- 8. Enter (Подтверждение/Запуск) ---
# pydirectinput.press('enter')