@echo off
REM Скрипт для запуска тестов на Windows

echo === Stellar Burgers API Tests ===
echo.

REM Проверяем, установлены ли зависимости
if not exist "venv" (
    echo Виртуальное окружение не найдено!
    echo Создайте его командой: python -m venv venv
    echo И установите зависимости: pip install -r requirements.txt
    exit /b 1
)

REM Активируем виртуальное окружение
call venv\Scripts\activate

REM Проверяем аргументы
if "%1"=="all" (
    echo Запуск всех тестов...
    pytest -v
) else if "%1"=="user" (
    echo Запуск тестов для пользователей...
    pytest tests/test_user*.py -v
) else if "%1"=="order" (
    echo Запуск тестов для заказов...
    pytest tests/test_*order*.py -v
) else if "%1"=="allure" (
    echo Запуск тестов с генерацией Allure отчета...
    pytest --alluredir=allure-results
    echo.
    echo Для просмотра отчета выполните: allure serve allure-results
) else if "%1"=="clean" (
    echo Очистка результатов тестов...
    if exist allure-results rmdir /s /q allure-results
    if exist .pytest_cache rmdir /s /q .pytest_cache
    for /d /r %%d in (__pycache__) do @if exist "%%d" rmdir /s /q "%%d"
    echo Очистка завершена
) else (
    echo Использование: run_tests.bat [опция]
    echo.
    echo Опции:
    echo   all     - Запустить все тесты
    echo   user    - Запустить тесты для пользователей
    echo   order   - Запустить тесты для заказов
    echo   allure  - Запустить тесты с генерацией Allure отчета
    echo   clean   - Очистить результаты тестов
    echo.
    echo Пример: run_tests.bat all
)
