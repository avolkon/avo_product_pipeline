# Данные: fashion_project_dataset

## Источник
Архив курса: https://code.s3.yandex.net/thefirstprofession/nod/fashion_project_dataset.zip (ссылка из урока «Проект. Пайплайн подготовки данных для классификации товаров»).

- Размер архива: 8 975 106 байт.
- sha256: `948620702216ea13e0073a61d66f90872545c2f0c6fd887e065a7e331053deac`.
- Распакован 2027-01-01 в `data/fashion_project_dataset/`. Сам zip в репозиторий не добавлен.

## Состав
| Путь | Содержание |
|---|---|
| `fashion_project_dataset/README.md` | описание датасета от составителей |
| `fashion_project_dataset/metadata.csv` | 1200 строк, 14 колонок; одна строка — один товар |
| `fashion_project_dataset/class_to_idx.csv` | Handbags 0, Shirts 1, Sports Shoes 2, Watches 3 |
| `fashion_project_dataset/images/{train,val,test}/{Handbags,Shirts,Sports Shoes,Watches}/` | 1200 изображений JPEG |

## Колонки metadata.csv
- Основные: `id`, `split`, `class_name`, `label`, `image_path`, `productDisplayName`.
- Дополнительные, для аудита: `gender`, `masterCategory`, `subCategory`, `articleType`, `baseColour`, `season`, `year`, `usage`.

## Что показал подсчёт
- train 840, val 180, test 180; в каждом классе 210 / 45 / 45.
- Все пути существуют, все изображения открываются.
- 16 изображений в оттенках серого; 1198 изображений 60×80, два другого размера.
- Подробности — в `Разработка/Харнесс_материалы.md`, раздел 6.

## Загрузка изображений

Изображения (1200 jpg) в репозиторий не кладутся: они публично доступны по ссылке из урока. Чтобы скачать и распаковать их в `data/fashion_project_dataset/images/`, выполните:

```bash
python data/download_data.py
```
