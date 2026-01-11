import os
import sqlite3

db_path = 'phonebook.db'

# Удаляем старую базу, если она есть
if os.path.exists(db_path):
    os.remove(db_path)
    print("Удалена старая база")

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Создаем таблицу contact с нужными колонками
cursor.execute('''
CREATE TABLE contact (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    first_name TEXT NOT NULL,
    last_name TEXT NOT NULL,
    middle_name TEXT,
    company TEXT,
    occupation TEXT,
    notes TEXT
);
''')

# Добавляем пару тестовых записей
cursor.execute('''
INSERT INTO contact (first_name, last_name, middle_name, company, occupation, notes) VALUES
('Иван', 'Иванов', 'Иванович', 'Akuvox', 'Производитель оборудования', 'Основной контакт по оборудованию'),
('Мария', 'Петрова', 'Александровна', 'ТехСервис', 'Поставщик комплектующих', '');
''')

conn.commit()
conn.close()
print("Создана новая база phonebook.db")