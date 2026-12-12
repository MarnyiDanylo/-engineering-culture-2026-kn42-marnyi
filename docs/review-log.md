# Журнал рев'ю

## ЛР3

- https://github.com/LyahovchukSergiy/engineering-culture-2026-template/pull/3
  Запасний PR курсу (у призначеного одногрупника `100kgtrotila` PR рефакторингу вже закритий): знайшов зламаний зріз пагінації `items[offset:limit]` при `offset > 0`, відсутню валідацію від'ємних `limit`/`offset` (422), повторний виклик `storage.list_all()` і заслабкі тести.
- https://github.com/LyahovchukSergiy/engineering-culture-2026-template/pull/4
  Запасний PR курсу (у призначеного одногрупника `bohdanmuko` не було відкритих PR): знайшов використання `ItemCreate` замість схеми часткового оновлення, відсутній `404` для неіснуючого `id`, `datetime.now(UTC)` у значенні за замовчуванням і прямий запис у `storage._items`.

Власний PR рефакторингу (#18) чекав на рев'ю понад 48 годин; зауважень від одногрупників не надійшло, тому злитий без вхідних коментарів.