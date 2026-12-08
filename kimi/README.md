# Версия для Kimi

Полный исходный код личного skill-only плагина `vuz-report-builder` версии 0.1.0. Внешние MCP-серверы и учётные данные не используются.

## Структура

- `kimi.plugin.json` — манифест плагина;
- `locales/zh-CN.json` — обязательная дополнительная локализация;
- `skills/university-report-writing/SKILL.md` — рабочая инструкция;
- `skills/university-report-writing/references/` — подробная рабочая выжимка требований СТО;
- `build_kplugin.py` — локальная сборка установочного пакета.

## Сборка

Из корня репозитория:

```bash
python3 kimi/build_kplugin.py
```

Результат: `dist/vuz-report-builder.kplugin`. Скрипт использует только стандартную библиотеку Python. Публикация личного плагина выполняется через Kimi Plugin Builder; публикация сама по себе не включает плагин — его нужно установить на странице плагинов в разделе **Custom → Created by me**.

При обновлении увеличивайте поле `version` в `kimi.plugin.json` и повторно соберите пакет.
