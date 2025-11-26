#Подключаю модуль для работы с ТГ
import telebot

#Подключаю модуль для работы с папками
import os

#Подключаю модуль для возможности паузы
import time

#Подключаю модуль, который может запустить отдельный поток программы
import threading

bot = telebot.TeleBot('8332868918:AAGNpefVmN7LUOpcPd7V2L-VlIMHSgpvxCc');

#Считываю в массив user_list список пользователей из файла
user_list = []
users = open("users.txt", "a+", encoding="utf-8")  # a+ — открыть на чтение/дозапись, создать если нет
users.seek(0)  # переходим в начало файла, чтобы прочитать содержимое

for line in users:
    user_list.append(line.strip())

#Открываю папку с учебными материалами
materials_folder = "../materials"
if not os.path.exists(materials_folder):
    os.mkdir(materials_folder)  # создаём папку, если её нет

#Событие на получение сообщения
@bot.message_handler(content_types=[
    'document', 'photo', 'video', 'audio',
    'voice', 'video_note', 'animation'
    ])
def get_text_messages(message):

    #Создаю временную переменную для сравнения (чтобы строка сравнивалась со строкой)
    user_id_str = str(message.from_user.id)

    #Условие, есть ли такой юзер в списке пользователей
    if user_id_str in user_list:
        bot.send_message(message.from_user.id, "Вы не являетесь администратором.")
        return

    if message.content_type == 'document':
        file_info = bot.get_file(message.document.file_id)
        file_name = message.document.file_name

    # === Скачиваем файл ===
    downloaded = bot.download_file(file_info.file_path)

    # === Сохраняем на диск ===
    f = open("../materials/" + file_name, "wb")
    f.write(downloaded)
    f.close()

    bot.send_message(
        message.from_user.id,
        "Спасибо, я сохранил файл для отправки."
    )

#Начинаю бесконечно слушать новые сообщения
bot.polling(none_stop=True, interval=0)

#Закрываю файл, который был открыт на запись
users.close()