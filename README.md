# git-practice-todo

Учебный репозиторий для практики локальных Git-комманд на небольшом проекте с реалистичной историей изменений.

## Назначение

Этот репозиторий нужен не для разработки полезного приложения, а для тренировки локальных Git-комманд:

- просмотра состояния рабочей директории и индекса
- добавления и снятия файлов из индекса
- анализа истории и содержимого коммитов
- отката изменений через `restore`, `reset`, `revert`
- работы со `stash`
- практики веток, merge и тегов
- очистки неотслеживаемых файлов через `clean`

## Структура учебного проекта

- `src/app.py` - точка входа маленького CLI-приложения со списком задач
- `src/storage.py` - in-memory хранилище задач и простые функции подсчета
- `src/utils.py` - форматирование вывода задач
- `tests/test_app.py` - небольшой набор тестов для практики diff и stash
- `data/.gitkeep` - пустая директория данных, оставленная в истории
- `.gitignore` - игнорирование Python cache и `*.log`

## История коммитов

Репозиторий уже содержит готовую историю, достаточную для практики `log`, `show`, `diff`, `blame`, `tag`, `branch` и `merge`.

1. `001: Initialize practice repository`
   Базовый старт с `README.md` и `.gitignore`.
2. `002: Add initial app entry point`
   Первая версия `src/app.py`.
3. `003: Add in-memory task storage`
   Появляется `src/storage.py`, логика выносится из `app.py`.
4. `004: Add tests and development notes`
   Добавлены тесты и документация.
5. `005: Add task rendering utilities`
   Появляется `src/utils.py`.
6. `006: Rename task formatter helper`
   Переименование helper-функции и связанные правки.
7. `007: Remove notes and add data directory`
   Удаление файла и добавление `data/.gitkeep`.
8. `008: Add task statistics output`
   Отдельный коммит в ветке `feature/stats`.
9. `009: Expand README usage section`
   Независимый коммит в `main`.
10. `010: Merge feature stats branch`
    Merge-коммит для практики истории ветвления.

Дополнительно:

- тег `v1.0`
- ветка `feature/stats`
- `stash@{0}` с незакоммиченными изменениями

## Текущее состояние репозитория

Репозиторий специально оставлен в смешанном состоянии, чтобы можно было сразу тренировать команды:

- `src/storage.py` - изменения уже в индексе
- `src/app.py` - изменения только в рабочей директории
- `temp.txt` - неотслеживаемый файл
- `scratch/` - неотслеживаемая директория
- `debug.log` - игнорируемый файл
- `stash@{0}` - сохраненное промежуточное состояние

## Сценарии для тренировки

### 1. Проверка состояния

Посмотреть, какие изменения staged, unstaged, untracked и ignored.

Подходящие команды:

- `git status`
- `git diff`
- `git diff --staged`
- `git diff HEAD`

### 2. Работа с индексом

Добавить, убрать из индекса и вернуть изменения файла.

Подходящие команды:

- `git add src/app.py`
- `git restore --staged src/storage.py`
- `git restore src/app.py`
- `git rm --cached <file>`

### 3. Анализ истории

Просмотреть историю, содержимое коммитов и версии файлов.

Подходящие команды:

- `git log`
- `git log --graph --oneline --decorate --all`
- `git log --stat`
- `git show`
- `git show <commit>`
- `git show <commit>:src/app.py`
- `git blame src/utils.py`

### 4. Сравнение ревизий

Сравнить разные коммиты и ветки между собой.

Подходящие команды:

- `git diff 005 006`
- `git diff 008..010`
- `git diff main...feature/stats`
- `git diff --name-status`

### 5. Откат изменений

Потренировать разные способы отмены без переписывания истории и с переписыванием локальной истории.

Подходящие команды:

- `git restore src/app.py`
- `git reset --soft HEAD~1`
- `git reset --mixed HEAD~1`
- `git reset --hard HEAD~1`
- `git revert <commit>`

### 6. Работа со stash

Проверить, какие изменения были сохранены, и вернуть их обратно.

Подходящие команды:

- `git stash list`
- `git stash show stash@{0}`
- `git stash pop`

### 7. Очистка мусора

Понять, что именно удалит `clean`, и потом применить удаление.

Подходящие команды:

- `git clean -n`
- `git clean -fd`

### 8. Ветки, merge и теги

Посмотреть, как устроена история с feature-веткой и merge-коммитом.

Подходящие команды:

- `git branch`
- `git switch feature/stats`
- `git switch main`
- `git merge feature/stats`
- `git tag`
- `git show v1.0`

## Команды, которые имеет смысл практиковать

- `git status`
- `git add`
- `git restore`
- `git restore --staged`
- `git rm`
- `git rm --cached`
- `git diff`
- `git diff --staged`
- `git diff HEAD`
- `git diff b1..b2`
- `git diff b1...b2`
- `git show`
- `git blame`
- `git commit`
- `git commit --amend`
- `git log`
- `git stash`
- `git stash list`
- `git stash pop`
- `git reset --soft`
- `git reset --mixed`
- `git reset --hard`
- `git revert`
- `git clean -n`
- `git clean -fd`
- `git branch`
- `git switch`
- `git merge`
- `git tag`