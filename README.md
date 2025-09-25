# BitrixBot_Test_Task
Телеграм бот, помогающий управлять лидами в Bitrix24 CRM.

### Запуск проекта.

1. Клонируйте репозиторий:
   ```
   git clone https://github.com/RenataGaripova/BitrixBot_Test_Task.git
   cd BitrixBot_Test_Task
   ```
2. Создайте и активируйте виртуальное окружение:
   ```
   python3 -m venv venv
   source venv/bin/activate
   ```
4. Установите зависимости:
   ```
   pip install -r requirements.txt
   ```
5. Для создания нового бота воспользуйтесь https://t.me/BotFather.
6. Для создания вебхука в Bitrix24, внутри CRM перейдите в каталог Ещё -> Настройки -> Интеграции -> Rest Api -> Создать входящий вебхук.
7. Добавьте crm, tasks, users в "Настройку прав" вебхука.
8. Создайте .env файл по примеру из env.example. Внесите токен бота и вебхук.
9. Запустите бота:
    ```
    python3 main.py
    ```
