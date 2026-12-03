# CI/CD Demo

[![Python CI Pipeline](https://github.com/Reevan8899/ci-cd-demo/actions/workflows/ci.yml/badge.svg?branch=main&event=push)](https://github.com/Reevan8899/ci-cd-demo/actions/workflows/ci.yml)

Калькулятор для практической работы № 12. Команды `add` и `divide` принимают целые числа. Деление на ноль возвращает ошибку.

```sh
python -m app add 2 3
python -m app divide -9 2
python -m pip install -r requirements.txt
python -m ruff check app tests
python -m pytest -v --cov=app --cov-report=term-missing
```

GitHub Actions выполняет линтинг, матричные тесты и кэширует загрузки pip. После успешного запуска на `main` конвейер имитирует деплой и публикует Docker-образ. Тег `v*` запускает отдельный workflow, который прикрепляет к релизу ZIP исходников и контрольную сумму. [Описание CI/CD](docs/ci-cd.md) · [Релизы](https://github.com/Reevan8899/ci-cd-demo/releases)
