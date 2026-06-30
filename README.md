🇷🇺 

Этот Python-скрипт с графическим интерфейсом автоматизирует создание красивых и информативных карточек для Anki при изучении английского языка. Вместо того чтобы вручную искать транскрипции, придумывать примеры и переводить слова, вы просто вводите список слов, а нейросеть Gemini делает всё остальное.

Скрипт генерирует файл формата TSV (Tab-Separated Values), который легко импортируется в Anki.
⚙️ Как настроить скрипт под себя

    Установите библиотеку для работы с API Google через терминал:
    pip install google-generativeai

    Получите бесплатный API-ключ в Google AI Studio.

    Откройте файл со скриптом (anki_gui.py) в любом текстовом редакторе.

    Найдите строку API_KEY = "ТВОЙ_API_КЛЮЧ_ЗДЕСЬ" в самом начале кода и вставьте туда свой ключ.

    Запустите скрипт: python anki_gui.py

🧠 Про наш Промпт (Prompt)

Промпт в этом скрипте настроен специально для русскоязычных пользователей, изучающих английский.

    Формат: Мы жестко требуем от нейросети возвращать данные в формате JSON. Это гарантирует, что программа всегда сможет правильно прочитать ответ и не сломается от лишнего текста.

    Кавычки: Внутри промпта есть строгое правило использовать только одинарные кавычки (') для HTML-тегов (например, class='details'). Это критически важно, так как двойные кавычки ломают синтаксис JSON.

    Контент: Промпт заставляет Gemini генерировать транскрипцию, уровень, частотность, коллокации (с переводом на русский), примеры в контексте (с переводом) и синонимы.

📥 Как импортировать файл в Anki

    Сгенерируйте карточки через интерфейс (по умолчанию создастся файл anki_deck.txt).

    Откройте Anki -> нажмите Файл (File) -> Импорт (Import).

    Выберите созданный файл anki_deck.txt.

    В окне настроек импорта проверьте следующее:

        Разделитель (Field separator): Табуляция (Tab).

        Тип карточки: Выберите ваш тип карточки, поддерживающий 4 поля.

        Отключите галочку "Разрешить HTML в полях".

    Настройте маппинг (соответствие) полей:

        Поле 1 -> Front (Слово)

        Поле 2 -> Audio (Пустое поле для AwesomeTTS)

        Поле 3 -> Translation (Перевод)

        Поле 4 -> Back (Сгенерированный HTML-код с примерами)

    Нажмите Импортировать. Готово! Аудио можно добавить позже прямо в Anki с помощью плагина AwesomeTTS.

🇬🇧 English Guide

This GUI-based Python script automates the creation of beautiful and comprehensive Anki flashcards for English learners. Instead of manually looking up transcriptions, crafting examples, and translating words, you simply provide a list of words, and the Gemini AI does the heavy lifting.

The script outputs a TSV (Tab-Separated Values) file that is perfectly formatted for direct import into Anki.
⚙️ How to Setup

    Install the Google Generative AI library via terminal:
    pip install google-generativeai

    Get your free API key from Google AI Studio.

    Open the script file (anki_gui.py) in any text editor.

    Locate the line API_KEY = "YOUR_API_KEY_HERE" near the top of the code and paste your actual API key.

    Run the script: python anki_gui.py

🧠 About the Prompt

The prompt used in this script is specifically tailored for Russian-speaking English learners.

    Format: We strictly instruct the AI to return data as a JSON object. This ensures the script can reliably parse the output without breaking due to conversational filler.

    Quotes Rule: There is a crucial instruction forcing the AI to use single quotes (') for HTML attributes (e.g., class='details'). This is necessary to prevent double quotes from invalidating the JSON syntax.

    Content: The prompt commands Gemini to generate transcriptions, CEFR levels, word frequency, collocations (with Russian translations), contextual examples, and synonyms.

📥 How to Import into Anki

    Generate your cards using the script's GUI (creates anki_deck.txt by default).

    Open Anki -> click File -> Import.

    Select your anki_deck.txt file.

    In the import options window, ensure the following:

        Field separator: Tab.

        Note Type: Select a note type that has at least 4 fields.

    Map the fields accordingly:

        Field 1 -> Front (The target word)

        Field 2 -> Audio (Empty placeholder for AwesomeTTS)

        Field 3 -> Translation (Short Russian translation)

        Field 4 -> Back (The generated HTML code with details)

    Click Import. You're done! You can bulk-add audio later within Anki using the AwesomeTTS add-on.
