# Технологии анализа и визуализации данных

| Работа | Тема | Основная среда | Датасеты |
| --- | --- | --- | --- |
| 1 | Настройка среды разработки и управление виртуальными окружениями | Anaconda Jupyter Notebook | Iris, Wine |
| 2 | Разведочный анализ данных | Anaconda Jupyter Notebook | Auto MPG, Palmer Penguins |
| 3 | Линейная регрессия | Anaconda Jupyter Notebook | Cars (R datasets), Advertising (ISL) |
| 4 | Сравнительный анализ алгоритмов классификации | Google Colab | Credit Approval, Dry Bean |
| 5 | Ансамблевые методы классификации | Google Colab | Credit Approval, Dry Bean (повторно из ЛР № 4 по заданию) |
| 6 | Методы автоматической кластеризации данных | Google Colab | Seeds, Wholesale Customers |
| 7 | Методы снижения размерности данных | Google Colab | Digits, Breast Cancer Wisconsin (Diagnostic) |
| 8 | Использование LLM для аналитики табличных данных | Anaconda Jupyter Notebook | Customer Shopping Trends, Customer Shopping Behavior |

## Лабораторная работа 1

- [Отчёт для защиты](lab1/report.docx) — версия с титульным листом БГУ ФПМИ, результатами аудита, снимками и графиками.
- [Блокнот Anaconda](lab1/lab1_anaconda.ipynb) — исходные результаты работы с таблицами pandas, два графика и контрольное обучение модели.
- [HTML-экспорт](lab1/lab1_anaconda.html) — копия блокнота для просмотра в браузере.
- [CSV](lab1/data), [графики](lab1/figures) и [вывод команд](lab1/outputs), включая [список пакетов conda](lab1/outputs/03_conda_list_lab1_terminal.txt).
- [Блокнот Colab](lab1/lab1_colab.ipynb) — фактические версии пакетов и диагностика двух облачных сеансов.
- [Снимки экрана](lab1/screenshots) — Anaconda Navigator, версии библиотек, выбор среды и результаты GPU и TPU.

В сеансе Tesla T4 проверены пять библиотек и видеопамять 15 360 МиБ. В отдельном сеансе TPU v5e-1 JAX обнаружил одно устройство TPU v5 lite. Для проверки Navigator отдельно создано и активировано окружение `dp2_lab01_gui`. В нём через Navigator установлены seaborn и scikit-learn вместе с numpy, pandas и matplotlib-base.

### Запуск блокнота Anaconda

```bash
conda create -n lab1_terminal python=3.11 numpy pandas matplotlib seaborn scikit-learn notebook ipykernel
conda activate lab1_terminal
python -m ipykernel install --user --name lab1_terminal --display-name 'Python (lab1_terminal)'
cd lab1
jupyter notebook
```

Откройте `lab1_anaconda.ipynb` и выберите ядро **Python (lab1_terminal)**. Если окружение уже есть, начните с его активации. Для повторения облачной проверки загрузите `lab1_colab.ipynb` в Google Colab и запустите ячейки аудита в соответствующих сеансах GPU и TPU.

## Лабораторная работа 2

- [Отчёт для защиты](lab2/report.docx) — подробный разбор каждого этапа работы с кодом ячеек, фактическим выводом, снимками Jupyter, таблицами результатов и пояснениями к девяти графикам.
- [Блокнот Anaconda](lab2/lab2_anaconda.ipynb) — аудит, очистка, распределения, выбросы и корреляции. Выводы ячеек и графики сохранены в блокноте.
- [Исходные данные](lab2/data) — Auto MPG, R. Quinlan ([UCI, CC BY 4.0](https://doi.org/10.24432/C5859H)), и Palmer Penguins, A. M. Horst, A. P. Hill, K. B. Gorman ([palmerpenguins, CC0](https://allisonhorst.github.io/palmerpenguins/)).
- [Графики](lab2/figures) — распределения, диаграммы размаха, тепловые карты и диаграммы рассеяния.
- [Снимки экрана](lab2/screenshots) — версии библиотек, аудит, очистка и сохранение результатов в Jupyter Notebook. Снимки 07–10 показывают итоговый вывод по выбросам и корреляциям для обоих наборов.
- [Таблицы результатов](lab2/outputs) — очищенные данные, матрицы корреляций Пирсона, границы и число выбросов по правилу IQR.

В Auto MPG шесть пропусков мощности заполнены медианой **93,5 л. с.** Сохранились все 398 строк, из которых 18 содержат статистические выбросы. В Palmer Penguins после удаления 11 неполных строк осталось 333 наблюдения. По общим границам IQR выбросов нет. Наиболее сильная связь в этом наборе — между длиной ласта и массой пингвина (**r = 0,873**).

### Запуск блокнота Anaconda

Используйте окружение `lab1_terminal` из первой работы. Если его ещё нет, создайте и зарегистрируйте ядро по инструкции выше. Затем из корня проекта выполните:

```bash
conda activate lab1_terminal
cd lab2
jupyter notebook
```

Откройте `lab2_anaconda.ipynb`, выберите **Python (lab1_terminal)** и выполните все ячейки. Блокнот загружает данные из локальных файлов и обновляет `figures/` и `outputs/`.

## Лабораторная работа 3

- [Отчёт для защиты](lab3/report.docx) — титульный лист БГУ ФПМИ, код, фактический вывод Jupyter, графики, таблицы и демонстрация симулятора.
- [Блокнот Anaconda](lab3/lab3_anaconda.ipynb) — парная регрессия Cars и три эксперимента Advertising с сохранёнными выводом и графиками.
- [Исходные данные](lab3/data) — Cars ([документация R](https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/cars.html), [CSV из Rdatasets](https://vincentarelbundock.github.io/Rdatasets/csv/datasets/cars.csv)) и Advertising ([данные авторов ISL](https://www.statlearning.com/resources-first-edition)).
- [Графики](lab3/figures), [снимки экрана](lab3/screenshots) и [результаты](lab3/outputs) — метрики, коэффициенты Advertising, тестовые прогнозы и модель с тремя признаками.
- [Приложение Streamlit](lab3/app.py) — прогноз продаж по трём рекламным бюджетам и интерактивный график.

На Cars модель оценила прирост расстояния до остановки в **3,6857 фута** на 1 милю/ч. Тестовый R² составил **0,6158**. На Advertising вариант **TV + radio** показал лучшие тестовые метрики (MAE **1,4443**, MSE **3,1379**, R² **0,9006**) среди трёх комбинаций признаков на одних и тех же 40 тестовых строках.

### Запуск блокнота Anaconda

Используйте окружение `lab1_terminal` из первой работы. Из корня проекта выполните:

```bash
conda activate lab1_terminal
cd lab3
jupyter notebook
```

Откройте `lab3_anaconda.ipynb`, выберите ядро **Python (lab1_terminal)** и выполните все ячейки. Блокнот использует локальные CSV и обновляет `figures/` и `outputs/`.

### Запуск симулятора

В окружении с Python 3.11 выполните из корня репозитория:

```bash
python -m pip install -r lab3/requirements-app.txt
python -m streamlit run lab3/app.py
```

Приложение загружает модель из `lab3/outputs/advertising_model.joblib`. Ползунки меняют бюджеты, а список над графиком выбирает канал, для которого показана линия прогноза.

## Лабораторная работа 4

- [Открыть в Google Colab](https://colab.research.google.com/github/Shidemi/data-analysis-visualization-labs/blob/main/lab4/lab4_colab.ipynb) или [скачать блокнот](lab4/lab4_colab.ipynb). Внутри все три части задания с сохранённым выводом.
- [Отчёт для защиты](lab4/report.docx) — разбор по пунктам задания с кодом и фактическим выводом Colab, таблицами подбора, матрицами ошибок, отчётами по классам всех восьми моделей и примерами тестовых прогнозов.
- [Исходные данные](lab4/data) — Credit Approval, J. R. Quinlan ([UCI, CC BY 4.0](https://doi.org/10.24432/C5FS30)), и Dry Bean, M. Koklu и I. A. Özkan ([UCI, CC BY 4.0](https://doi.org/10.24432/C50S4B)).
- [Результаты](lab4/outputs) — базовые и итоговые метрики, результаты перебора, классификационные отчёты, матрицы ошибок и прогнозы.
- [Графики](lab4/figures) — матрицы ошибок, зависимость CV macro-F1 от числа соседей kNN и [интерактивная матрица Plotly](lab4/figures/confusion_explorer.html). Для просмотра HTML скачайте его и откройте в браузере.

По тестовому macro-F1 на Credit Approval лидирует **MLP (0,8364)**, а на Dry Bean — **SVM (0,9347)**. Подбор повысил тестовый macro-F1 у одной из четырёх моделей на Credit Approval и у трёх из четырёх на Dry Bean.

В Colab выберите **Среда выполнения → Выполнить все**. Блокнот на CPU автоматически получает оба набора данных, обучает четыре базовые модели на каждом наборе и подбирает параметры через `GridSearchCV` с пятью стратифицированными фолдами. В панели **Файлы** доступны `lab4/figures/`, `lab4/outputs/` и архив `lab4/lab4_results.zip`.

## Лабораторная работа 5

- [Открыть в Google Colab](https://colab.research.google.com/github/Shidemi/data-analysis-visualization-labs/blob/main/lab5/lab5_colab.ipynb) или [скачать блокнот](lab5/lab5_colab.ipynb). Все три части задания разобраны по шагам. Сохранены примеры исходных и преобразованных строк, распределения классов, прогнозы, отчёты и графики.
- [Отчёт для защиты](lab5/report.docx) — пояснения к каждому этапу, фрагменты пронумерованных ячеек, фактический вывод, матрицы ошибок, сводное сравнение с ЛР № 4 и проверка пунктов задания. В приложениях приведены восемь классификационных отчётов и код расчёта метрик.
- [Данные ЛР № 4](lab4/data) — Credit Approval и Dry Bean. Блокнот сверяет индексы и истинные метки с тестовыми выборками ЛР № 4.
- [Результаты](lab5/outputs) — сводное сравнение с ЛР № 4, параметры бустинга, классификационные отчёты, матрицы ошибок и прогнозы.
- [Графики](lab5/figures) — восемь матриц ошибок для двух наборов и сравнение тестового macro-F1.

Лучший тестовый macro-F1 на Credit Approval показал **Random Forest (0,8394)**, на Dry Bean — **стэкинг (0,9370)**. Прирост к лучшим моделям ЛР № 4 составил **+0,0029** и **+0,0023** соответственно.

В Colab выберите среду **CPU** и нажмите **Среда выполнения → Выполнить все**. Блокнот установит зависимости, загрузит материалы ЛР № 4 и обучит Random Forest, XGBoost, LightGBM и стэкинг. В панели **Файлы** появится `lab5/lab5_results.zip`. Сохранённые в репозитории результаты получены локальным прогоном блокнота.

## Лабораторная работа 6

- [Открыть в Google Colab](https://colab.research.google.com/github/Shidemi/data-analysis-visualization-labs/blob/main/lab6/lab6_colab.ipynb) или [скачать блокнот](lab6/lab6_colab.ipynb). Внутри все три части задания с формулами, кодом, сохранённым выводом, графиками и выводами по каждому набору.
- [Отчёт для защиты](lab6/report.docx) — подготовка данных, параметры трёх алгоритмов, диаграммы, дендрограммы и сравнение результатов.
- [Исходные данные](lab6/data) — Seeds, Charytanowicz и соавт. ([UCI, CC BY 4.0](https://doi.org/10.24432/C5H30K)), и Wholesale Customers, M. Cardoso ([UCI, CC BY 4.0](https://doi.org/10.24432/C5030X)).
- [Результаты](lab6/outputs) — метки объектов, координаты PCA, подбор параметров, размеры кластеров и [метрики](lab6/outputs/metrics.csv), включая [сравнение на общих объектах](lab6/outputs/metrics_common_subset.csv).
- [Графики](lab6/figures) — кривые подбора параметров, диаграммы рассеяния для всех алгоритмов и дендрограммы Уорда. Для просмотра [интерактивной диаграммы](lab6/figures/cluster_explorer.html) скачайте HTML и откройте его в браузере или запустите соответствующую ячейку в Colab.

Метод «локтя» дал **k = 3** на обоих наборах. На общем подмножестве Seeds лучший силуэт у **DBSCAN (0,5419)** при 55 шумовых точках из 210. На общем подмножестве Wholesale Customers лучший силуэт у **K-Means (0,2721)**. При полном покрытии Wholesale Customers его силуэт равен **0,2583**.

В Colab выберите **Среда выполнения → Выполнить все**. Блокнот работает на CPU, загружает исходные файлы UCI и создаёт `lab6/lab6_results.zip`, который можно скачать из панели **Файлы**. Сохранённые в репозитории результаты получены локальным прогоном блокнота.

## Лабораторная работа 7

- [Открыть в Google Colab](https://colab.research.google.com/github/Shidemi/data-analysis-visualization-labs/blob/main/lab7/lab7_colab.ipynb) или [скачать блокнот](lab7/lab7_colab.ipynb). Внутри все три части задания с пояснениями, формулами, кодом, сохранённым выводом, графиками и разбором результатов.
- Наборы поставляются со scikit-learn. [Digits](https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_digits.html) содержит 1 797 изображений с 64 признаками, [Wisconsin Diagnostic](https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_breast_cancer.html) — 569 наблюдений с 30 признаками.
- [Графики](lab7/figures) включают кривые дисперсии PCA, двумерные проекции PCA, t-SNE и UMAP и сравнение гиперпараметров нелинейных методов.
- [Результаты](lab7/outputs) содержат аудит, координаты проекций, метрики, предсказания, [пороги PCA](lab7/outputs/pca_thresholds.csv) и [сравнение SVM](lab7/outputs/validation.csv) до и после PCA.
- [Отчёт для защиты](lab7/report.docx) содержит ход работы, графики и фактические результаты.

В Colab выберите **Среда выполнения → Выполнить все**. Блокнот работает на CPU, устанавливает `umap-learn` и сохраняет `lab7/lab7_results.zip`, который можно скачать из панели **Файлы**. Выводы и графики в репозитории сохранены после локального прогона ноутбука в Jupyter.

## Лабораторная работа 8

- [Открыть в Google Colab](https://colab.research.google.com/github/Shidemi/data-analysis-visualization-labs/blob/main/lab8/lab8_colab.ipynb) или [скачать ноутбук Colab](lab8/lab8_colab.ipynb). Внутри пошаговые пояснения, сохранённый вывод и графики.
- [Блокнот Anaconda](lab8/lab8_anaconda.ipynb) содержит анализ двух таблиц, запросы к LLM, программную реализацию признаков, оценку предложений и проверку гипотез.
- [Отчёт для защиты](lab8/report.docx) описывает ход работы, результаты тестов и проверку чисел в отчётах модели.
- [Источники и CSV](lab8/data) содержат сведения о Customer Shopping Trends и Customer Shopping Behavior.
- [Результаты](lab8/outputs) содержат статистики, JSON-метрики, входы и ответы API, экспертные оценки и тесты. Отдельно доступны Markdown-отчёты по [Customer Shopping Trends](lab8/outputs/shopping_trends/management_report.md) и [Customer Shopping Behavior](lab8/outputs/retail_transactions/management_report.md). [Графики](lab8/figures) включают матрицы Пирсона и проверки связей на полных таблицах.

Сохранённые ответы получены от **Ministral 3 3B Instruct** через локальный HTTP API MLX. В Customer Shopping Trends связь чека с оценкой не достигла уровня значимости 0,05 (ρ = 0,0304, p = 0,0578). В Customer Shopping Behavior более долгой доставке сопутствовали более низкие оценки (ρ = −0,2626, p < 0,001, n = 10 000). Связь сохранилась при проверке по одной транзакции на клиента.

### Запуск в Google Colab

Выберите CPU и выполните все ячейки. Блокнот загружает исходные файлы и заново рассчитывает статистики, тесты и графики. По умолчанию он воспроизводит запросы с сохранёнными ответами Ministral. Для новых запросов добавьте `OPENROUTER_API_KEY` в Secrets и включите `USE_OPENROUTER` в первой ячейке. После выполнения в панели «Файлы» появится `lab8_colab_results.zip`.

### Запуск в Anaconda

```bash
conda activate lab1_terminal
cd lab8
python -m pip install -r requirements.txt
jupyter notebook
```

Откройте `lab8_anaconda.ipynb` с ядром **Python (lab1_terminal)** и выполните все ячейки. Блокнот загружает CSV Customer Shopping Trends с Kaggle через `curl` при первом запуске. Для неизменённых запросов можно использовать сохранённые ответы модели.

Для новых ответов запустите Jupyter из процесса с переменной `OPENROUTER_API_KEY` или `MISTRAL_API_KEY`. Провайдера можно явно выбрать через `LAB8_PROVIDER=openrouter` или `LAB8_PROVIDER=mistral`. Если нужны заданная модель или другой доступный тариф, укажите её идентификатор через `LAB8_MODEL`. В API передаются схема без идентификаторов, матрица корреляций и агрегированные метрики. Для локального HTTP-вызова код принимает `LAB8_PROVIDER=local_mistral`, адрес `LAB8_LOCAL_URL` (например, `http://127.0.0.1:8763/v1`) и название модели `LAB8_MODEL`. [Версия локальных весов](https://huggingface.co/vinci00/ministral-3-mlx-4bit/tree/c2e618c35ee77d6d03102942ac845fa48bdb384e). Облачные вызовы описаны в документации [OpenRouter](https://openrouter.ai/docs/api/api-reference/chat/send-chat-completion-request) и [Mistral AI](https://docs.mistral.ai/api/endpoint/chat).

[Условия курса](AGENTS.md).
