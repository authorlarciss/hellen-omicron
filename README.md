# hellen-omicron

Генератор проектов экосистемы Hellenic. Не шаблон, который копируют и чистят, —
**генератор**: проект создаётся из описания, следов шаблона в нём не остаётся.

```bash
hellen new myproject --domain=my --role=beta
hellen check myproject
hellen roles myproject
```

## Что создаётся

Проект = домен. Внутри — пакеты-кольца: `alpha` (типы) → `beta` (логика) →
`delta` (реализации) → `gamma` (поверхности) → `psi` (сборка). Импорт только вниз;
это проверяет `import-linter`, а не дисциплина.

Генерируется:

```
pyproject.toml      # [project] + [tool.hellen] + настройки инструментов
Makefile            # install/check, обёртки над инструментами
README.md
.gitignore          # включая .hellen/
lambda/README.md   # место для ADR
src/<пакет>/        # alpha всегда, плюс запрошенная роль
tests/
```

## Манифест

```toml
[tool.hellen]
name = "hellen-my"
domain = "my"
primary_role = "beta"
roles = ["alpha", "beta"]
provides = []
consumes = []
```

`roles` не назначаются рукой: они выводятся из дерева (наличие `<роль>/public`)
и сверяются в `hellen check`. Расхождение — провал проверки, а не предупреждение.

## Проверка

`hellen check` прогоняет по порядку: манифест → `.hellen` в `.gitignore` →
`ruff format` → `ruff check` → `mypy` → `import-linter` → `pytest`.
Отсутствующий инструмент — пропуск с пояснением, а не падение.

## Рабочий след

Заметки и кэши — в `.hellen/`, он не коммитится. Признак проекта экосистемы —
`[tool.hellen]` в `pyproject.toml`, а не наличие каталога.
