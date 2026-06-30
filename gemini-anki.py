import tkinter as tk
from tkinter import messagebox, scrolledtext, filedialog
import google.generativeai as genai
import json
import csv
import time
import threading
import os

# --- SETTINGS ---
API_KEY = "ТВОЙ_API_КЛЮЧ_ЗДЕСЬ"  # Put your Gemini API key here so you don't have to enter it in the GUI every time

# --- PROMPT TEMPLATE ---
# NOTE: This prompt is specifically designed to generate cards with RUSSIAN translations and explanations.
PROMPT_TEMPLATE = """
Ты эксперт-лингвист. Твоя задача — составить карточку для английского слова "{word}".
Верни ответ СТРОГО в формате JSON с двумя ключами:
1. "translation": точный и краткий перевод слова на русский язык.
2. "back_html": HTML-код, строго соответствующий шаблону ниже, заполненный актуальными данными для слова "{word}".

ВАЖНО: Внутри строки "back_html" используй ТОЛЬКО одинарные кавычки (') для всех HTML-атрибутов (например, class='transcription'). Не используй двойные кавычки внутри HTML-кода, чтобы не ломать JSON-формат!

Шаблон HTML (сохрани все классы, теги и форматирование, придумай подходящие примеры, добавь релевантные эмодзи):

<div class='transcription'>/[транскрипция]/</div>
<hr>
<div class='details'>
  <span class='level'>Level: [Уровень, например B2] 🎓</span> | 
  <span class='freq'>Freq: [Частотность, например 6/10] 📊</span> | 
  <span class='usage'>[Current/Obsolete] ✅</span> | 
  <span class='style'>[Стиль: Neutral / Medical / Informal и т.д.]</span>
</div>

<ul class='collocations'>
  <li><b>[Коллокация 1]</b> ([Strong/Medium]) — [перевод на русский]</li>
  <li><b>[Коллокация 2]</b> ([Strong/Medium]) — [перевод на русский]</li>
  <li><b>[Коллокация 3]</b> ([Strong/Medium]) — [перевод на русский]</li>
  <li><b>[Коллокация 4]</b> ([Strong/Medium]) — [перевод на русский]</li>
</ul>

<div class='examples'>
  <div class='example-item'>
    <p class='en'>[Эмодзи] [Пример 1 с выделенным тегом <b>{word}</b>]</p>
    <p class='ru'>[Перевод примера 1 на русский]</p>
  </div>
  <div class='example-item'>
    <p class='en'>[Эмодзи] [Пример 2 с выделенным тегом <b>{word}</b>]</p>
    <p class='ru'>[Перевод примера 2 на русский]</p>
  </div>
  <div class='example-item'>
    <p class='en'>[Эмодзи] [Пример 3 с выделенным тегом <b>{word}</b>]</p>
    <p class='ru'>[Перевод примера 3 на русский]</p>
  </div>
</div>

<div class='synonyms'>
  <b>Word Family:</b> [однокоренные слова, например: aggravating (adj)] <br>
  <b>Synonyms:</b> [синонимы с указанием стиля, например: worsen (neutral)]
</div>
"""

# --- CORE GENERATION LOGIC ---
def generate_cards(words, output_path, log_widget, button_widget):
    genai.configure(api_key=API_KEY)
    model = genai.GenerativeModel('gemini-3.5-flash')

    try:
        with open(output_path, 'w', encoding='utf-8', newline='') as f:
            writer = csv.writer(f, delimiter='\t')
            
            for word in words:
                word = word.strip()
                if not word:
                    continue
                
                log_widget.insert(tk.END, f"⏳ Processing: {word}...\n")
                log_widget.see(tk.END)
                
                prompt = PROMPT_TEMPLATE.format(word=word)
                
                try:
                    response = model.generate_content(
                        prompt,
                        generation_config={"response_mime_type": "application/json"}
                    )
                    data = json.loads(response.text)
                    translation = data.get("translation", "")
                    back_html = data.get("back_html", "").replace('\n', '').replace('\r', '')
                    
                    writer.writerow([word, "", translation, back_html])
                    log_widget.insert(tk.END, f"✅ Success: {word}\n")
                    
                    time.sleep(2)
                    
                except Exception as e:
                    log_widget.insert(tk.END, f"❌ Error ({word}): {e}\n")
                
                log_widget.see(tk.END)
                
        log_widget.insert(tk.END, f"\n🎉 Done! File saved to:\n{output_path}\n")
    except Exception as e:
        log_widget.insert(tk.END, f"🛑 Critical file write error: {e}\n")
    finally:
        button_widget.config(state=tk.NORMAL)

# --- GUI FUNCTIONS ---
def browse_directory():
    selected_dir = filedialog.askdirectory()
    if selected_dir:
        dir_entry.delete(0, tk.END)
        dir_entry.insert(0, selected_dir)

def start_generation():
    if API_KEY == "ТВОЙ_API_КЛЮЧ_ЗДЕСЬ" or not API_KEY:
        messagebox.showwarning("Warning", "Please insert your API key into the script code (API_KEY variable).")
        return
        
    words_raw = words_text.get("1.0", tk.END).strip()
    output_dir = dir_entry.get().strip()
    file_name = file_entry.get().strip()
    
    if not words_raw:
        messagebox.showwarning("Warning", "The word list is empty. Please enter at least one word.")
        return
    if not output_dir:
        messagebox.showwarning("Warning", "Please select or enter an output directory.")
        return
    if not file_name:
        file_name = "anki_deck.txt"
        
    full_path = os.path.join(output_dir, file_name)
    words_list = words_raw.split('\n')
    
    generate_btn.config(state=tk.DISABLED)
    log_text.delete("1.0", tk.END)
    log_text.insert(tk.END, "🚀 Starting generation...\n\n")
    
    threading.Thread(
        target=generate_cards, 
        args=(words_list, full_path, log_text, generate_btn), 
        daemon=True
    ).start()
    
# --- GRAPHICAL USER INTERFACE (TKINTER GRID) ---
root = tk.Tk()
root.title("Anki Card Generator (Gemini AI)")
root.geometry("540x600") 
root.resizable(False, False)

# Configure layout weights for responsive horizontal filling (Fixed method name)
root.columnconfigure(0, weight=1)

# Main container with nice padding
main_frame = tk.Frame(root, padx=15, pady=15)
main_frame.grid(row=0, column=0, sticky="nsew")
main_frame.columnconfigure(0, weight=1)

# 0. API Key Notice
notice_label = tk.Label(main_frame, text="API Key is loaded directly from the script code.", fg="gray", font=("Arial", 9, "italic"))
notice_label.grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 10))

# 1. Output Directory Section
dir_label = tk.Label(main_frame, text="Output Directory:", font=("Arial", 10, "bold"))
dir_label.grid(row=1, column=0, columnspan=2, sticky="w", pady=(5, 2))

# Sub-frame for entry and browse button to keep them on the same line perfectly
dir_frame = tk.Frame(main_frame)
dir_frame.grid(row=2, column=0, columnspan=2, sticky="ew", pady=(0, 5))
dir_frame.columnconfigure(0, weight=1)

dir_entry = tk.Entry(dir_frame, font=("Arial", 10))
dir_entry.insert(0, os.getcwd())
dir_entry.grid(row=0, column=0, sticky="ew", padx=(0, 5), ipady=3)

browse_btn = tk.Button(dir_frame, text="Browse...", font=("Arial", 9), command=browse_directory)
browse_btn.grid(row=0, column=1, sticky="e")

# 2. Output File Name Section
file_label = tk.Label(main_frame, text="Output File Name:", font=("Arial", 10, "bold"))
file_label.grid(row=3, column=0, columnspan=2, sticky="w", pady=(5, 2))

file_entry = tk.Entry(main_frame, font=("Arial", 10))
file_entry.insert(0, "anki_deck.txt")
file_entry.grid(row=4, column=0, columnspan=2, sticky="ew", pady=(0, 10), ipady=3)

# 3. Words Input Section
words_label = tk.Label(main_frame, text="Words (one per line):", font=("Arial", 10, "bold"))
words_label.grid(row=5, column=0, columnspan=2, sticky="w", pady=(5, 2))

words_text = scrolledtext.ScrolledText(main_frame, height=8, font=("Arial", 10))
words_text.grid(row=6, column=0, columnspan=2, sticky="ew", pady=(0, 10))
words_text.insert("1.0", "grapple\naggravate\nperplex\nubiquitous")

# 4. Generate Button
generate_btn = tk.Button(main_frame, text="Generate Cards", font=("Arial", 11, "bold"), bg="#4CAF50", fg="white", command=start_generation)
generate_btn.grid(row=7, column=0, columnspan=2, pady=10, ipady=4, ipadx=15)

# 5. Process Log Section
log_label = tk.Label(main_frame, text="Process Log:", font=("Arial", 10, "bold"))
log_label.grid(row=8, column=0, columnspan=2, sticky="w", pady=(5, 2))

log_text = scrolledtext.ScrolledText(main_frame, height=6, font=("Courier", 9), bg="#f4f4f4")
log_text.grid(row=9, column=0, columnspan=2, sticky="ew")

root.mainloop()