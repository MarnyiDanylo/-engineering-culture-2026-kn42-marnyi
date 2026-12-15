# Changelog

Формат за Keep a Changelog 1.1.0, версії за SemVer 2.0.0.

## [Unreleased]

## [0.1.0] - 2026-12-16

### Added

- Перший реліз сервісу «Афіша подій» у Docker-образі для запуску однією командою.
- Фільтрація подій за статусом (`GET /items?status=...`) та сортування за датою створення (`sort=created_at` / `-created_at`).
- Часткове оновлення події (`PATCH /items/{item_id}`) та видалення події (`DELETE /items/{item_id}`).