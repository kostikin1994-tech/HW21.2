
import os
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs


# Получаем абсолютный путь к папке, где находится server.py
BASE_DIR = os.path.dirname(os.path.abspath(__file__))


class RequestHandler(BaseHTTPRequestHandler):

    # Обработка GET-запросов
    def do_GET(self):

        # Если запрошен неизвестный адрес — возвращаем 404
        if self.path != "/":
            self.send_error_page(404, "404.html")
            return

        try:
            # Читаем страницу контактов
            file_path = os.path.join(BASE_DIR, "contacts.html")

            with open(file_path, "r", encoding="utf-8") as file:
                html_content = file.read()

            # Отправляем успешный ответ
            self.send_response(200)
            self.send_header(
                "Content-Type",
                "text/html; charset=utf-8"
            )
            self.end_headers()

            self.wfile.write(html_content.encode("utf-8"))

        except Exception as error:
            print(f"Ошибка сервера: {error}")
            self.send_error_page(500, "500.html")

    # Отправка HTML-страниц ошибок
    def send_error_page(self, status_code, filename):

        try:
            file_path = os.path.join(BASE_DIR, filename)

            with open(file_path, "r", encoding="utf-8") as file:
                html_content = file.read()

            self.send_response(status_code)
            self.send_header(
                "Content-Type",
                "text/html; charset=utf-8"
            )
            self.end_headers()

            self.wfile.write(html_content.encode("utf-8"))

        except FileNotFoundError:
            # Если файл ошибки отсутствует, используем стандартный ответ
            self.send_error(status_code)

    # Обработка POST-запросов
    def do_POST(self):

        try:
            # Получаем размер данных из заголовка запроса
            content_length = int(self.headers.get("Content-Length", 0))

            # Читаем данные из тела запроса
            post_data = self.rfile.read(content_length)

            # Декодируем данные и разбираем поля формы
            decoded_data = post_data.decode("utf-8")
            form_data = parse_qs(decoded_data)

            # Выводим полученные данные в консоль
            print("Получены данные формы:")

            for key, value in form_data.items():
                print(f"{key}: {value[0]}")

            # Отправляем ответ браузеру
            self.send_response(200)
            self.send_header(
                "Content-Type",
                "text/html; charset=utf-8"
            )
            self.end_headers()

            response = "<h1>Данные успешно получены!</h1>"
            self.wfile.write(response.encode("utf-8"))

        except Exception as error:
            print(f"Ошибка обработки POST: {error}")
            self.send_error(500)


# Настраиваем адрес и порт сервера
server_address = ("", 8000)

# Создаём HTTP-сервер
httpd = HTTPServer(server_address, RequestHandler)

print("Сервер запущен: http://localhost:8000")

# Запускаем сервер
httpd.serve_forever()

