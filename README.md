# hellen-omicron

Генератор проектов экосистемы Hellenic. Не шаблон, который копируют и чистят, —
**генератор**: проект создаётся из описания, следов шаблона в нём не остаётся.

Правила экосистемы живут рядом: `../hellen-docs/AGENTS.md` (как не ошибаться),
`../hellen-docs/HANDOFF.md` (где остановились), `../hellen-docs/CHARTER.md` (почему так).

```bash
hellen new myproject --domain=my --role=beta
hellen check myproject
hellen modules myproject
```

## Что создаётся

Карта репозитория греческая, и она полная:

```
hellen_my/     код: роли alpha…psi, у каждой public/ и _internal/
tau/           тесты, зеркалят роли
lambda/        документы и ADR
eta/           инструменты репозитория
omega/         релизные артефакты
```

Каркас полный: все десять модулей есть всегда, как в BaseLar. Роль проекта
(`--role`) задаёт только `primary_role` в манифесте — состав модулей от неё
не зависит: проект с одним модулем некуда расширять.

Модули **независимы**: иерархии между ними нет, связи — только через
`psi/contracts/<module>.py`. `public` не лезет в `_internal` кроме `resolver`;
`psi` знает всех, его не знает никто. Всё это проверяет `import-linter`,
а не договорённость.

## Манифест

```toml
[tool.hellen]
name = "hellen-my"
domain = "my"
primary_role = "beta"
modules = ["alpha", "beta", "delta", "epsilon", "gamma", "iota", "mu", "sigma", "zeta", "psi"]
provides = []
consumes = []
```

`modules` не назначаются рукой: они выводятся из дерева (каталог роли с
`__init__.py`) и сверяются в `hellen check`. `primary_role` объявляется
человеком и проверяется на наличие в дереве. Расхождение — провал проверки,
а не предупреждение.

## Проверка

`hellen check` прогоняет по порядку: манифест → `.hellen` в `.gitignore` →
`ruff format` → `ruff check` → `mypy` → `import-linter` → `pytest`.
Отсутствующий инструмент — пропуск с пояснением, а не падение.

## Рабочий след

Заметки и кэши — в `.hellen/`, он не коммитится. Признак проекта экосистемы —
`[tool.hellen]` в `pyproject.toml`, а не наличие каталога.
