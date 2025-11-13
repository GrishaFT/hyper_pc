import tkinter as tk
from PIL import Image, ImageTk
import requests
from io import BytesIO

# Функция загрузки изображения по URL
def load_image_from_url(url, size=(200, 150)):
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        img_data = BytesIO(response.content)
        img = Image.open(img_data)
        img = img.resize(size, Image.LANCZOS)
        return ImageTk.PhotoImage(img)
    except Exception as e:
        print(f"❌ Ошибка загрузки изображения: {e}")
        # Возвращаем плейсхолдер, если изображение не загрузилось
        placeholder = Image.new("RGB", size, color="#cccccc")
        draw = ImageDraw.Draw(placeholder)
        draw.text((size[0]//4, size[1]//2), "No Image", fill="black")
        return ImageTk.PhotoImage(placeholder)

# Импортируем ImageDraw для плейсхолдера (если ошибка)
from PIL import ImageDraw

# Создание карточки
def create_card(parent, title, description, bg_color, image_url):
    frame = tk.Frame(parent, bg=bg_color, padx=15, pady=15, relief="raised", bd=2)
    frame.pack(fill="both", expand=True, padx=10, pady=10)

    # Заголовок
    title_label = tk.Label(frame, text=title, font=("Arial", 18, "bold"), bg=bg_color, fg="white")
    title_label.pack(pady=(10, 5))

    # Описание
    desc_label = tk.Label(frame, text=description, font=("Arial", 12), bg=bg_color, fg="white", wraplength=300, justify="center")
    desc_label.pack(pady=(5, 10))

    # Кнопка "Подробнее"
    btn = tk.Button(frame, text="Подробнее", font=("Arial", 10, "bold"), bg="white", fg="black", relief="flat",
                    activebackground="#f0f0f0", padx=10, pady=5)
    btn.pack(pady=5)

    # Загрузка и отображение изображения
    photo = load_image_from_url(image_url, (250, 200))
    if photo:
        img_label = tk.Label(frame, image=photo, bg=bg_color)
        img_label.image = photo  # Сохраняем ссылку!
        img_label.pack(pady=10)

    return frame

# Главное окно
root = tk.Tk()
root.title("HYPERPC — Игровые ПК")
root.geometry("1000x750")
root.configure(bg="black")

# Верхнее меню
menu_frame = tk.Frame(root, bg="black", height=50)
menu_frame.pack(fill="x")

logo_label = tk.Label(menu_frame, text="HYPERPC", font=("Arial", 16, "bold"), fg="white", bg="black")
logo_label.pack(side="left", padx=20)

menu_items = ["Игровые ПК", "Рабочие станции", "Ноутбуки", "Серверы", "Каталог", "Услуги", "Поддержка", "Компания"]
for item in menu_items:
    label = tk.Label(menu_frame, text=item, font=("Arial", 10), fg="white", bg="black", padx=10)
    label.pack(side="left")

# Контейнер для карточек
main_frame = tk.Frame(root, bg="black")
main_frame.pack(fill="both", expand=True, padx=10, pady=10)

# Список карточек: (название, описание, цвет фона, URL изображения)
cards = [
    ("PLAY", "Начало Ваших побед", "#5cdede", "https://placehold.co/600x400/5cdede/ffffff?text=PLAY+PC"),
    ("LUMEN", "Игровой. Мощный. Премиальный", "#8a2be2", "https://placehold.co/600x400/8a2be2/ffffff?text=LUMEN+PC"),
    ("CONCEPT", "Без компромиссов. Для избранных", "#9c8b8b", "https://placehold.co/600x400/9c8b8b/ffffff?text=CONCEPT+PC"),
    ("AMPERE", "Рабочая станция. Для профессионалов", "#4682b4", "https://placehold.co/600x400/4682b4/ffffff?text=AMPERE+PC"),
]

# Создаём сетку 2x2
for i, (title, desc, color, url) in enumerate(cards):
    row = i // 2
    col = i % 2
    frame = tk.Frame(main_frame, bg=color)
    frame.grid(row=row, column=col, sticky="nsew", padx=10, pady=10)
    create_card(frame, title, desc, color, url)

# Растягиваем ячейки
main_frame.grid_rowconfigure(0, weight=1)
main_frame.grid_rowconfigure(1, weight=1)
main_frame.grid_columnconfigure(0, weight=1)
main_frame.grid_columnconfigure(1, weight=1)

# Запуск
root.mainloop()