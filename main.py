"""
Домашнее задание к лекции 7. «Подготовка к собеседованию»

Задание 1: Реализация класса Stack
Задание 2: Проверка сбалансированности скобок
Задание 3: Рефакторинг кода для работы с почтой (PEP8)
"""

import email
import smtplib
import imaplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart


class Stack:
    """
    Класс для реализации стека (LIFO - Last In, First Out).

    Стек - это абстрактный тип данных, представляющий список элементов,
    организованных по принципу "последним пришёл — первым вышел".
    """

    def __init__(self):
        """Инициализация пустого стека."""
        self._items = []  # Используем список для хранения элементов стека

    def is_empty(self):
        """
        Проверка стека на пустоту.

        Returns:
            bool: True если стек пустой, False если содержит элементы
        """
        return len(self._items) == 0

    def push(self, item):
        """
        Добавляет новый элемент на вершину стека.

        Args:
            item: Элемент для добавления в стек
        """
        self._items.append(item)

    def pop(self):
        """
        Удаляет верхний элемент стека и возвращает его.

        Returns:
            Верхний элемент стека

        Raises:
            IndexError: Если стек пустой
        """
        if self.is_empty():
            raise IndexError("Стек пустой, нельзя выполнить операцию pop")
        return self._items.pop()

    def peek(self):
        """
        Возвращает верхний элемент стека без удаления.

        Returns:
            Верхний элемент стека

        Raises:
            IndexError: Если стек пустой
        """
        if self.is_empty():
            raise IndexError("Стек пустой, нельзя выполнить операцию peek")
        return self._items[-1]

    def size(self):
        """
        Возвращает количество элементов в стеке.

        Returns:
            int: Количество элементов в стеке
        """
        return len(self._items)


def check_brackets_balance(brackets_string):
    """
    Проверяет сбалансированность скобок в строке.

    Сбалансированность скобок означает, что каждый открывающий символ
    имеет соответствующий ему закрывающий, и пары скобок правильно вложены.

    Args:
        brackets_string (str): Строка со скобками для проверки

    Returns:
        str: "Сбалансированно" или "Несбалансированно"
    """
    # Словарь соответствия открывающих и закрывающих скобок
    bracket_pairs = {
        '(': ')',
        '[': ']',
        '{': '}'
    }

    # Создаем стек для отслеживания открывающих скобок
    stack = Stack()

    # Проходим по каждому символу в строке
    for char in brackets_string:
        # Если символ - открывающая скобка, добавляем в стек
        if char in bracket_pairs:
            stack.push(char)
        # Если символ - закрывающая скобка
        elif char in bracket_pairs.values():
            # Если стек пустой, значит нет соответствующей открывающей скобки
            if stack.is_empty():
                return "Несбалансированно"

            # Получаем последнюю открывающую скобку из стека
            last_opening = stack.pop()

            # Проверяем, соответствует ли закрывающая скобка открывающей
            if bracket_pairs[last_opening] != char:
                return "Несбалансированно"

    # Если стек пустой после обработки всех символов, скобки сбалансированы
    return "Сбалансированно" if stack.is_empty() else "Несбалансированно"


class EmailManager:
    """
    Класс для работы с электронной почтой через Gmail.

    Обеспечивает отправку и получение писем с соблюдением стандарта PEP8.
    
    РЕФАКТОРИНГ ДО/ПОСЛЕ:
    
    ДО (исходный код с ошибками):
    =============================
    import email
    import smtplib
    import imaplib
    from email.MIMEText import MIMEText          # ОШИБКА: неправильный импорт
    from email.MIMEMultipart import MIMEMultipart # ОШИБКА: неправильный импорт
    
    GMAIL_SMTP = "smtp.gmail.com"                # Глобальные константы
    GMAIL_IMAP = "imap.gmail.com"
    
    l = 'login@gmail.com'                        # ОШИБКА: не по PEP8 (одна буква)
    passwORD = 'qwerty'                          # ОШИБКА: не по PEP8 (смешанный регистр)
    subject = 'Subject'                          # Захардкоженные значения
    recipients = ['vasya@email.com', 'petya@email.com']
    message = 'Message'
    header = None
    
    #send message
    msg = MIMEMultipart()
    msg['From'] = l                              # Использование переменной l
    msg['To'] = ', '.join(recipients)
    msg['Subject'] = subject
    msg.attach(MIMEText(message))
    
    ms = smtplib.SMTP(GMAIL_SMTP, 587)          # ОШИБКА: неправильный вызов sendmail
    ms.ehlo()
    ms.starttls()
    ms.ehlo()
    ms.login(l, passwORD)                        # Использование переменной l
    ms.sendmail(l,                               # ОШИБКА: неправильные аргументы
    ms, msg.as_string())                         # ОШИБКА: ms вместо recipients!
    
    ms.quit()
    
    #recieve
    mail = imaplib.IMAP4_SSL(GMAIL_IMAP)
    mail.login(l, passwORD)                      # Использование переменной l
    mail.list()
    mail.select("inbox")
    criterion = '(HEADER Subject "%s")' % header if header else 'ALL'  # ОШИБКА: устаревший % форматирование
    result, data = mail.uid('search', None, criterion)
    assert data[0], 'There are no letters with current header'  # ОШИБКА: assert вместо try/except
    latest_email_uid = data[0].split()[-1]
    result, data = mail.uid('fetch', latest_email_uid, '(RFC822)')
    raw_email = data[0][1]
    email_message = email.message_from_string(raw_email)  # ОШИБКА: устаревший метод
    mail.logout()
    
    ПОСЛЕ (отрефакторенный код):
    ===========================
    
    ДЕТАЛЬНЫЙ СПИСОК ИСПРАВЛЕНИЙ:
    =============================
    1. ИМПОРТЫ:
       ДО:  from email.MIMEText import MIMEText
       ПОСЛЕ: from email.mime.text import MIMEText
       ПРИЧИНА: Неправильный путь импорта (MIMEText вместо mime.text)
    
    2. ПЕРЕМЕННЫЕ (PEP8):
       ДО:  l = 'login@gmail.com'
       ПОСЛЕ: self.login = login
       ПРИЧИНА: Одна буква не соответствует PEP8, должна быть snake_case
       
       ДО:  passwORD = 'qwerty'
       ПОСЛЕ: self.password = password
       ПРИЧИНА: Смешанный регистр не соответствует PEP8
    
    3. КРИТИЧЕСКАЯ ОШИБКА В SENDMAIL:
       ДО:  ms.sendmail(l, ms, msg.as_string())
       ПОСЛЕ: server.sendmail(self.login, recipients, msg.as_string())
       ПРИЧИНА: Неправильные аргументы! Второй аргумент должен быть recipients, а не ms
    
    4. ЗАХАРДКОЖЕННЫЕ ЗНАЧЕНИЯ:
       ДО:  subject = 'Subject' (глобальная переменная)
       ПОСЛЕ: def send_email(self, recipients, subject, message) (параметр метода)
       ПРИЧИНА: Все значения должны быть параметрами методов, а не константами
    
    5. УСТАРЕВШИЕ МЕТОДЫ:
       ДО:  email.message_from_string(raw_email)
       ПОСЛЕ: email.message_from_bytes(raw_email)
       ПРИЧИНА: message_from_string устарел, нужно использовать message_from_bytes
       
       ДО:  '(HEADER Subject "%s")' % header
       ПОСЛЕ: '(HEADER Subject "{}")'.format(header)
       ПРИЧИНА: % форматирование устарело, рекомендуется .format() или f-strings
    
    6. ОБРАБОТКА ОШИБОК:
       ДО:  assert data[0], 'There are no letters with current header'
       ПОСЛЕ: if not data[0]: return None (в try/except блоке)
       ПРИЧИНА: assert не подходит для обработки пользовательских ошибок
    
    7. СТРУКТУРА КОДА:
       ДО:  Весь код в глобальной области
       ПОСЛЕ: Класс EmailManager с методами send_email() и receive_email()
       ПРИЧИНА: Инкапсуляция, переиспользование, соответствие ООП принципам
    
    8. ДОКУМЕНТАЦИЯ:
       ДО:  Отсутствует
       ПОСЛЕ: Docstring для всех методов с описанием параметров и возвращаемых значений
       ПРИЧИНА: Улучшение читаемости и понимания кода
    
    9. КОНСТАНТЫ:
       ДО:  GMAIL_SMTP = "smtp.gmail.com" (глобальные)
       ПОСЛЕ: self.GMAIL_SMTP = "smtp.gmail.com" (атрибуты класса)
       ПРИЧИНА: Инкапсуляция констант внутри класса
    
    10. ИМЕНОВАНИЕ ПЕРЕМЕННЫХ:
        ДО:  ms = smtplib.SMTP(...)
        ПОСЛЕ: server = smtplib.SMTP(...)
        ПРИЧИНА: Более описательное имя переменной
    """

    # Константы для Gmail серверов (вынесены в класс)
    GMAIL_SMTP = "smtp.gmail.com"
    GMAIL_IMAP = "imap.gmail.com"
    SMTP_PORT = 587

    def __init__(self, login, password):
        """
        Инициализация менеджера почты.

        Args:
            login (str): Логин (email) для входа в Gmail
            password (str): Пароль для входа в Gmail
        """
        self.login = login      # Вместо глобальной переменной l
        self.password = password # Вместо глобальной переменной passwORD

    def send_email(self, recipients, subject, message):
        """
        Отправляет email сообщение.

        Args:
            recipients (list): Список получателей
            subject (str): Тема письма
            message (str): Текст сообщения

        Returns:
            bool: True если письмо отправлено успешно, False в противном случае
        """
        try:
            # Создаем объект сообщения
            msg = MIMEMultipart()
            msg['From'] = self.login
            msg['To'] = ', '.join(recipients)
            msg['Subject'] = subject
            msg.attach(MIMEText(message))

            # Устанавливаем соединение с SMTP сервером
            server = smtplib.SMTP(self.GMAIL_SMTP, self.SMTP_PORT)
            server.ehlo()  # Идентифицируемся с SMTP сервером
            server.starttls()  # Включаем TLS шифрование
            server.ehlo()  # Повторная идентификация с шифрованием

            # Авторизуемся и отправляем письмо
            server.login(self.login, self.password)
            server.sendmail(self.login, recipients, msg.as_string())  # ИСПРАВЛЕНО: правильные аргументы
            server.quit()

            return True

        except Exception as e:
            print("Ошибка при отправке письма: {}".format(e))
            return False

    def receive_email(self, header=None):
        """
        Получает последнее письмо из папки "Входящие".

        Args:
            header (str, optional): Фильтр по заголовку письма

        Returns:
            email.message.Message: Объект письма или None в случае ошибки
        """
        try:
            # Подключаемся к IMAP серверу
            mail = imaplib.IMAP4_SSL(self.GMAIL_IMAP)
            mail.login(self.login, self.password)
            mail.list()  # Получаем список папок
            mail.select("inbox")  # Выбираем папку "Входящие"

            # Формируем критерий поиска
            criterion = ('(HEADER Subject "{}")'.format(header)  # ИСПРАВЛЕНО: .format() вместо %
                         if header else 'ALL')

            # Ищем письма по критерию
            result, data = mail.uid('search', None, criterion)

            if not data[0]:  # ИСПРАВЛЕНО: try/except вместо assert
                print('Нет писем с указанным заголовком')
                return None

            # Получаем UID последнего письма
            latest_email_uid = data[0].split()[-1]

            # Получаем содержимое письма
            result, data = mail.uid('fetch', latest_email_uid, '(RFC822)')
            raw_email = data[0][1]

            # Парсим письмо
            email_message = email.message_from_bytes(raw_email)  # ИСПРАВЛЕНО: message_from_bytes вместо message_from_string

            mail.logout()
            return email_message

        except Exception as e:
            print("Ошибка при получении письма: {}".format(e))
            return None


def test_stack():
    """Тестирование функциональности класса Stack."""
    print("=== Тестирование класса Stack ===")

    # Создаем новый стек
    stack = Stack()

    # Проверяем, что стек пустой
    print(f"Стек пустой: {stack.is_empty()}")
    print(f"Размер стека: {stack.size()}")

    # Добавляем элементы
    stack.push(1)
    stack.push(2)
    stack.push(3)

    print("После добавления элементов:")
    print(f"Стек пустой: {stack.is_empty()}")
    print(f"Размер стека: {stack.size()}")
    print(f"Верхний элемент (peek): {stack.peek()}")

    # Удаляем элементы
    print(f"Удаляем элемент: {stack.pop()}")
    print(f"Размер стека после pop: {stack.size()}")
    print(f"Верхний элемент после pop: {stack.peek()}")

    print()


def test_brackets_balance():
    """Тестирование функции проверки сбалансированности скобок."""
    print("=== Тестирование проверки сбалансированности скобок ===")

    # Тестовые случаи
    test_cases = [
        "(((([{}]))))",  # Сбалансированно
        "[([])((([[[]]])))]{()}",  # Сбалансированно
        "{{[()]}}",  # Сбалансированно
        "}{}",  # Несбалансированно
        "{{[(])]}}",  # Несбалансированно
        "[[{())}]",  # Несбалансированно
        "()",  # Сбалансированно
        "((()))",  # Сбалансированно
        "(()",  # Несбалансированно
        "())",  # Несбалансированно
    ]

    for test_string in test_cases:
        result = check_brackets_balance(test_string)
        print(f"'{test_string}' -> {result}")

    print()


def test_email_manager():
    """Тестирование класса EmailManager."""
    print("=== Тестирование класса EmailManager ===")

    # Создаем экземпляр менеджера почты
    # В реальном использовании нужно указать настоящие данные
    email_manager = EmailManager("test@gmail.com", "password")

    print("EmailManager создан успешно")
    print(f"Логин: {email_manager.login}")
    print(f"SMTP сервер: {email_manager.GMAIL_SMTP}")
    print(f"IMAP сервер: {email_manager.GMAIL_IMAP}")

    # Пример отправки письма (закомментировано, так как нужны реальные данные)
    # recipients = ['recipient@example.com']
    # subject = 'Тестовое письмо'
    # message = 'Это тестовое сообщение'
    # success = email_manager.send_email(recipients, subject, message)
    # print(f"Письмо отправлено: {success}")

    print()


def main():
    """Основная функция для демонстрации всех заданий."""
    print("Домашнее задание к лекции 7. «Подготовка к собеседованию»")
    print("=" * 60)

    # Задание 1: Тестирование класса Stack
    test_stack()

    # Задание 2: Тестирование проверки скобок
    test_brackets_balance()

    # Задание 3: Тестирование класса EmailManager
    test_email_manager()

    print("Все задания выполнены!")


if __name__ == '__main__':
    main()
