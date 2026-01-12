# pdf_to_audio.py
# Берём PDF-файл и делаем из него аудиокнигу

# Импорты
from PyPDF2 import PdfReader   # библиотека для чтения PDF
from gtts import gTTS          # Text-to-Speech (Google)(позволяет превращать текст в аудио (mp3) с помощью сервиса Google)
import sys                     #позволяет программе взаимодействовать с самой системой, где запускается скрипт,  содержит функции и переменные для работы с самой программой Python и её окружением.(напр:pdf_file = sys.argv[1],sys.exit(1))
import os                      #позволяет программе взаимодействовать с компьютером, файловой системой и папками

# Функция для извлечения текста из PDF
def extract_text_from_pdf(filename):#это путь к PDF
    reader = PdfReader(filename) #•	Создаём объект PdfReader, который открывает PDF, reader теперь хранит все страницы и метаданные PDF
    text = ""  # сюда будем собирать текст со всех страниц
    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n"
    return text

# Функция для преобразования текста в речь
def text_to_speech(text, output_file):#текст, который нужно озвучить
    tts = gTTS(text=text, lang="ru")
    tts.save(output_file)

# Главная функция
def main():
    if len(sys.argv) != 2:
        print("Использование: python pdf_to_audio.py <pdf-файл>")
        sys.exit(1)

    pdf_file = sys.argv[1]

    if not os.path.exists(pdf_file):
        print("PDF-файл не найден")
        sys.exit(1)

    print("Начинаю создание аудиокниги из PDF...")

    pdf_text = extract_text_from_pdf(pdf_file)
    print("Текст из PDF извлечён!")

    if not pdf_text.strip():
        print("В PDF нет текста")
        sys.exit(1)

    text_to_speech(pdf_text, "audiobook.mp3")
    print("Аудиокнига готова! Файл audiobook.mp3")


# Точка входа
if __name__ == "__main__":
    main()
