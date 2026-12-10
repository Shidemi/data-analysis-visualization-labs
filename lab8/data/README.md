# Источники данных лабораторной работы 8

| Файл | Источник | Наблюдение |
| --- | --- | --- |
| `shopping_trends.csv` | [Customer Shopping Trends Dataset, Sourav Banerjee, Kaggle](https://www.kaggle.com/datasets/iamsouravbanerjee/customer-shopping-trends-dataset). Файл `shopping_trends_updated.csv` | 3 900 синтетических записей о покупках. Оценка, возраст, сезон, категория и сумма в USD. |
| [retail_transactions.csv](retail_transactions.csv) | [Customer-Shopping-Trends-Analysis, Rudrajit Das](https://github.com/rudrascience/Customer-Shopping-Trends-Analysis/blob/a1c6c0ba6fead2fef6740068379fb4d9a98413d5/customer_shopping_behavior.csv). [Материалы обработки на Kaggle](https://www.kaggle.com/code/rudrajit55555/cleaning-customer-shopping-trends/input) | 10 000 розничных транзакций. Дата, рейтинг, возраст, категория, количество, сумма в INR и параметры доставки. Репозиторий источника использует [Apache 2.0](LICENSE-retail.txt). |

Первый CSV скачивается из открытого архива Kaggle при запуске ноутбука, если его нет в `data/`. Можно также скачать архив вручную и сохранить `shopping_trends_updated.csv` в этой папке как `shopping_trends.csv`.

SHA-256 исходных файлов:

```text
3e05d375388b7f74039bfeefd41405075e0b0643e1d04a77de1ed11cd1e68dd5  shopping_trends.csv
046b6923c8732076d12a542e36c4562143a7ea24293a57a6803a1a5df51d0b46  retail_transactions.csv
```
