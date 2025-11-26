#!/bin/bash

# Скрипт для запуска тестов с различными опциями

echo "=== Stellar Burgers API Tests ==="
echo ""

# Проверяем, установлены ли зависимости
if [ ! -d "venv" ]; then
    echo "❌ Виртуальное окружение не найдено!"
    echo "Создайте его командой: python -m venv venv"
    echo "И установите зависимости: pip install -r requirements.txt"
    exit 1
fi

# Активируем виртуальное окружение
source venv/bin/activate

# Проверяем аргументы
case "$1" in
    "all")
        echo "🚀 Запуск всех тестов..."
        pytest -v
        ;;
    "user")
        echo "👤 Запуск тестов для пользователей..."
        pytest tests/test_user*.py -v
        ;;
    "order")
        echo "🍔 Запуск тестов для заказов..."
        pytest tests/test_*order*.py -v
        ;;
    "allure")
        echo "📊 Запуск тестов с генерацией Allure отчета..."
        pytest --alluredir=allure-results
        echo ""
        echo "Для просмотра отчета выполните: allure serve allure-results"
        ;;
    "clean")
        echo "🧹 Очистка результатов тестов..."
        rm -rf allure-results/
        rm -rf .pytest_cache/
        find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null
        echo "✅ Очистка завершена"
        ;;
    *)
        echo "Использование: ./run_tests.sh [опция]"
        echo ""
        echo "Опции:"
        echo "  all     - Запустить все тесты"
        echo "  user    - Запустить тесты для пользователей"
        echo "  order   - Запустить тесты для заказов"
        echo "  allure  - Запустить тесты с генерацией Allure отчета"
        echo "  clean   - Очистить результаты тестов"
        echo ""
        echo "Пример: ./run_tests.sh all"
        ;;
esac
