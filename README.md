# Прототип сайта Альфастоун (alfastoun.ru)

_Статический HTML — основа для SEO-органики по изделиям из акрилового и полиэфирного камня._

## Как открыть локально

```powershell
cd "C:\Users\user\Desktop\CURSOR\Альфастоун\сайт"
py -m http.server 8081
```

Затем: http://localhost:8081/

## Сборка

```powershell
cd "C:\Users\user\Desktop\CURSOR\Альфастоун\сайт"
py _setup_assets.py
py build_site.py
```

Опционально — обработка рендеров из `d:\D\РЕНДЫ все`:

```powershell
py _process_assets.py
py build_site.py
```

## Карта URL

| Раздел | Путь |
|--------|------|
| Главная | `/` |
| Столешницы | `/stoleshnitsy/` |
| Подоконники | `/podokonniki/` |
| Мойки (+ Atlanta) | `/rakoviny/` |
| Душевые | `/dushevye/` |
| Ресепшн | `/recepcion/` |
| Мебель | `/mebel/` |
| Облицовка | `/oblicovka/` |
| Лестницы | `/lestnitsy/` |
| Декоры | `/dekory/` |
| Сравнение | `/dekory/sravnenie.html?ids=...` |
| Акции | `/akciya/` |
| Дизайнерам | `/dizaineram/` |
| Подрядчикам | `/podryadchikam/` |
| Опт | `/opt/` |
| Портфолио | `/portfolio/` |
| О производстве | `/o-proizvodstve/` |
| Как работаем | `/kak-rabotaem/` |
| Гарантия | `/garantiya/` |
| Контакты | `/kontakty/` |
| Блог | `/blog/` |

## Дизайн

- Фон: `#e8e8ea`, `#f4f4f5`
- Акцент: `#c41e3a` (красный)
- Шрифты: Philosopher + Roboto
