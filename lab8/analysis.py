"""Reproducible computations and API client for the tabular analytics lab."""

import hashlib
from io import BytesIO
import json
import os
import re
import subprocess
from zipfile import ZipFile

import pandas as pd
import requests
from scipy import stats

SEED = 42
ALPHA = 0.05
DATASETS = {
    "shopping_trends": {
        "title": "Customer Shopping Trends",
        "amount": "Purchase Amount (USD)",
        "quantity": None,
        "date": None,
        "currency": "USD",
    },
    "retail_transactions": {
        "title": "Customer Shopping Behavior",
        "amount": "Purchase Amount (₹)",
        "quantity": "Quantity",
        "date": "Purchase Date",
        "currency": "INR",
    },
}
CATEGORY = "Category"
PRODUCT = "Item Purchased"
RATING = "Review Rating"
CUSTOMER = "Customer ID"
IDENTIFIERS = {CUSTOMER, "Transaction ID"}
FEATURES = {
    "category_avg_amount": ("Средний чек категории", 3, 5,
                             "Удобен для сравнения категорий, но одинаков внутри категории"),
    "category_amount_ratio": ("Чек / средний чек категории", 5, 5,
                               "Показывает отклонение от типичного уровня своей категории"),
    "age_band": ("Возрастная группа", 3, 5,
                 "Упрощает сегментацию, но теряет внутризональные различия"),
    "is_weekend": ("Покупка в выходной", 4, 5,
                   "Позволяет сравнивать будни и выходные по фактической дате"),
    "purchase_month": ("Месяц покупки", 3, 5,
                       "Подходит для сезонного анализа, но агрегирует разные годы"),
    "amount_per_unit": ("Сумма покупки / количество", 5, 5,
                        "Позволяет сравнивать среднюю сумму за единицу между сделками"),
    "repeat_buyer": ("Была предыдущая покупка", 4, 5,
                     "Разделяет новых и вернувшихся покупателей"),
    "high_rating": ("Оценка не ниже 4", 2, 5,
                    "Подходит для доли высоких оценок, но теряет градации"),
    "category_purchase_frequency": ("Частота покупок по категории", 3, 3,
                                    "Требуется определить период и способ достроить историю покупок"),
    "discounted_amount_ratio": ("Пересчитанная сумма со скидкой", 2, 3,
                                "Нужно подтвердить, что исходный чек ещё не учитывает скидку"),
    "age_discount_ratio": ("Скидка по возрастной группе", 2, 1,
                           "Доступен флаг скидки, процент в таблице отсутствует"),
    "payment_method_spend_ratio": ("Средний чек способа оплаты / общий средний", 4, 5,
                                  "Показывает отклонение среднего чека в платёжном сегменте"),
    "brand_average_rating": ("Средняя оценка по бренду", 5, 5,
                             "Сравнивает отзывы по брендам, при малых группах нужен размер группы"),
}


def json_text(value):
    return json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False)


def save_json(path, value):
    path.write_text(json_text(value) + "\n", encoding="utf-8")


def load_table(path, spec):
    if not path.exists() and path.name == "shopping_trends.csv":
        url = ("https://www.kaggle.com/api/v1/datasets/download/"
               "iamsouravbanerjee/customer-shopping-trends-dataset")
        archive_bytes = subprocess.run(
            ["curl", "--fail", "--silent", "--show-error", "--location", "--max-time", "90", url],
            check=True, stdout=subprocess.PIPE,
        ).stdout
        with ZipFile(BytesIO(archive_bytes)) as archive:
            data = archive.read("shopping_trends_updated.csv")
        digest = hashlib.sha256(data).hexdigest()
        if digest != "3e05d375388b7f74039bfeefd41405075e0b0643e1d04a77de1ed11cd1e68dd5":
            raise ValueError("Исходный CSV Kaggle изменился")
        path.write_bytes(data)
    table = pd.read_csv(path)
    if spec["date"]:
        table[spec["date"]] = pd.to_datetime(table[spec["date"]], format="%Y-%m-%d")
    if len(table) < 100 or not table[RATING].dropna().between(1, 5).all():
        raise ValueError(f"Недостаточно строк или некорректный диапазон оценок в {path.name}")
    return table


def numeric_columns(table):
    return [c for c in table.select_dtypes("number") if c not in IDENTIFIERS]


def allowed_features(spec):
    names = ["category_avg_amount", "category_amount_ratio", "age_band",
             "repeat_buyer", "high_rating"]
    if spec["date"]:
        names += ["is_weekend", "purchase_month"]
    if spec["quantity"]:
        names.append("amount_per_unit")
    return names


def metadata(dataset, sample, spec):
    amount = spec["amount"]
    input_columns = {
        "category_avg_amount": [CATEGORY, amount],
        "category_amount_ratio": [CATEGORY, amount],
        "age_band": ["Age"],
        "is_weekend": [spec["date"]],
        "purchase_month": [spec["date"]],
        "amount_per_unit": [amount, spec["quantity"]],
        "repeat_buyer": ["Previous Purchases"],
        "high_rating": [RATING],
    }
    return {
        "dataset": dataset,
        "sample_size": len(sample),
        "schema": [
            {"column": name, "dtype": ("string" if pd.api.types.is_string_dtype(dtype)
                                       else str(dtype))}
            for name, dtype in sample.dtypes.items() if name not in IDENTIFIERS
        ],
        "feature_operations": [
            {"id": name, "meaning": FEATURES[name][0], "columns": input_columns[name]}
            for name in allowed_features(spec)
        ],
        "amount_column": spec["amount"],
        "currency": spec["currency"],
    }


def aggregate(sample, spec):
    groups = sample.groupby(CATEGORY)[RATING].agg(["mean", "count"]).reset_index()
    groups.columns = ["category", "mean_rating", "ratings_count"]
    groups["mean_rating"] = groups["mean_rating"].round(3)
    if spec["quantity"]:
        counts = sample.groupby(PRODUCT)[spec["quantity"]].sum()
        ranking_unit = "единицы товара"
    else:
        counts = sample[PRODUCT].value_counts()
        ranking_unit = "строки покупок"
    top = (counts.rename("count").rename_axis("product").reset_index()
           .sort_values(["count", "product"], ascending=[False, True]).head(3))
    missing = sample.isna().sum()
    return {
        "sample_size": len(sample),
        "currency": spec["currency"],
        "mean_purchase_amount": round(float(sample[spec["amount"]].mean()), 2),
        "mean_rating_by_category": json.loads(groups.to_json(orient="records")),
        "top_products_unit": ranking_unit,
        "top_3_products": top.to_dict("records"),
        "missing_values_total": int(missing.sum()),
        "missing_values_by_column": missing[missing.gt(0)].to_dict(),
    }


def correlation_payload(dataset, sample, correlations):
    rating_pairs = correlations[RATING].drop(RATING).dropna().round(4)
    rating_pairs = rating_pairs.loc[rating_pairs.abs().sort_values(ascending=False).index]
    return {
        "dataset": dataset,
        "sample_size": len(sample),
        "pearson_r": json.loads(correlations.round(4).to_json(orient="index")),
        "rating_pairs": [{"x": name, "pearson_r": value} for name, value in rating_pairs.items()],
        "y_required": RATING,
        "allowed_x": rating_pairs.index.tolist(),
    }


PROMPTS = {
    "features": """Предложи 3 новых признака для анализа покупок, опираясь на схему.
Выбери три разных id из feature_operations. Для каждого скопируй его массив columns
как есть. Дополнительные поля, комбинации полей и производные выражения запрещены
в columns. Формула и бизнес-смысл — по одной короткой фразе без внутренних кавычек.
Ответ только JSON-объект, без разметки и комментариев:
{"ideas":[{"id":"id операции","name":"название","columns":["столбец"],
"formula":"формула","business_reason":"зачем нужен признак"}]}.""",
    "hypothesis": """Интерпретируй матрицу Пирсона для разведочной выборки.
Выбери одну наиболее обоснованную проверяемую гипотезу о монотонной связи
с оценкой на полной таблице. Начни с первой строки rating_pairs, отсортированных
по модулю r, и скопируй из неё x и pearson_r без повторного вычисления.
y — точное значение y_required. Для проверки используется двусторонний тест
Спирмена (H0: rho = 0). Кратко предложи возможное бизнес-объяснение и ограничение.
В тексте не указывай числовых коэффициентов, p-значений, значимости или причинности.
Ответ только JSON-объект:
{"x":"столбец","y":"столбец","pearson_r":0.0,"hypothesis":"гипотеза",
"business_reason":"объяснение","limitation":"ограничение"}.""",
    "report": """Напиши короткий отчёт для руководителя на русском в Markdown.
Сразу начни с заголовка. Размер выборки — число строк покупок, не число клиентов.
Первый пункт запиши как «Средний чек: <mean_purchase_amount> <currency>».
Не вычисляй общую сумму покупок. Скопируй средние оценки всех категорий с числом
оценок и ровно три указанных товара в исходном порядке с количеством и исходной единицей,
общее число пропусков. Названия и цифры скопируй буквально, включая все знаки
после точки, без округления. Одна строка на категорию или товар.
Используй списки и короткое замечание о границах анализа. Без блока кода.""",
}


def provider_config():
    provider = os.getenv("LAB8_PROVIDER")
    if not provider:
        if os.getenv("OPENROUTER_API_KEY"):
            provider = "openrouter"
        elif os.getenv("MISTRAL_API_KEY"):
            provider = "mistral"
        elif os.getenv("LAB8_LOCAL_URL"):
            provider = "local_mistral"
        else:
            return None
    if provider == "local_mistral":
        url = os.environ["LAB8_LOCAL_URL"]
        if not url.startswith(("http://127.0.0.1:", "http://localhost:")):
            raise ValueError("Для локального запуска укажите адрес loopback")
        return provider, url.rstrip("/") + "/chat/completions", os.environ["LAB8_MODEL"], None
    url, default_model, key_name = {
        "openrouter": ("https://openrouter.ai/api/v1/chat/completions",
                       "openrouter/free", "OPENROUTER_API_KEY"),
        "mistral": ("https://api.mistral.ai/v1/chat/completions",
                    "mistral-small-latest", "MISTRAL_API_KEY"),
    }[provider]
    key = os.getenv(key_name)
    if not key:
        raise RuntimeError(f"Для {provider} требуется {key_name}")
    return provider, url, os.getenv("LAB8_MODEL", default_model), key


def parse_object(content):
    document = re.sub(r"^\x60{3}(?:json)?\s*|\s*\x60{3}$", "", content.strip())
    result = json.loads(document, strict=False)
    if not isinstance(result, dict):
        raise ValueError("Ожидался JSON-объект")
    return result


def validated_answer(stage, content, payload):
    if stage == "report":
        fenced = re.match(r"^\x60{3}(?:markdown|md)?[^\S\n]*\n(.*?)\n\x60{3}",
                          content.strip(), flags=re.DOTALL)
        report = fenced[1].strip() if fenced else content.strip()
        if not report.startswith("#"):
            raise ValueError("В отчёте должен быть Markdown-заголовок")
        return report
    result = parse_object(content)
    if stage == "features":
        ideas = result["ideas"]
        ids = [idea["id"] for idea in ideas]
        columns = {field["column"] for field in payload["schema"]}
        if not 3 <= len(ids) <= 5 or len(set(ids)) != len(ids):
            raise ValueError("Нужно от трёх до пяти различных идей")
        supported = {op["id"] for op in payload["feature_operations"]}
        if payload["dataset"] == "shopping_trends":
            supported.add("payment_method_spend_ratio")
        if payload["dataset"] == "retail_transactions":
            supported.add("brand_average_rating")
        if not supported.intersection(ids):
            raise ValueError("В ответе нет признака с воспроизводимой формулой")
        for idea in ideas:
            if (not isinstance(idea["columns"], list) or not idea["columns"]
                    or set(idea["columns"]) - columns
                    or any(not isinstance(idea[key], str) or not idea[key].strip()
                           for key in ("name", "formula", "business_reason"))):
                raise ValueError("Признак содержит некорректное описание или столбцы")
    elif (result["x"] != payload["rating_pairs"][0]["x"]
          or result["pearson_r"] != payload["rating_pairs"][0]["pearson_r"]
          or result["y"] != payload["y_required"]
          or any(not isinstance(result[key], str) or not result[key].strip()
                 for key in ("hypothesis", "business_reason", "limitation"))):
        raise ValueError("Гипотеза содержит недопустимые переменные или описание")
    return result


def prompt_for(stage, payload):
    prompt = PROMPTS[stage]
    if stage == "hypothesis":
        pair = payload["rating_pairs"][0]
        prompt += (f"\nКандидат с наибольшим |r|: x={pair['x']}, "
                   f"y={payload['y_required']}, pearson_r={pair['pearson_r']}. "
                   "Сформулируй бизнес-гипотезу для этих двух полей.")
    return prompt


def ask_model(stage, payload, output_dir, config):
    prompt = prompt_for(stage, payload)
    digest = hashlib.sha256(json_text({"prompt": prompt, "payload": payload})
                            .encode("utf-8")).hexdigest()
    filename = output_dir / f"{stage}_response.json"
    if filename.exists():
        saved = json.loads(filename.read_text(encoding="utf-8"))
        same_model = not config or (
            saved["provider"] == config[0] and saved["requested_model"] == config[2])
        if saved["input_sha256"] == digest and same_model:
            return validated_answer(stage, saved["content"], payload), saved
    if not config:
        raise RuntimeError("Нужен ключ API или сохранённый ответ для текущего запроса")
    provider, url, model, key = config
    request = {
        "model": "default_model" if provider == "local_mistral" else model,
        "messages": [
            {"role": "system", "content": "Ты аналитик розничных данных. Соблюдай формат и используй только входные данные."},
            {"role": "user", "content": f"{prompt}\n\nВходной JSON\n{json_text(payload)}"},
        ],
        "temperature": 0.0,
        "max_tokens": 1300,
    }
    if stage != "report" and provider in {"mistral", "openrouter"}:
        request["response_format"] = {"type": "json_object"}
    headers = {"Authorization": f"Bearer {key}"} if key else {}
    response = requests.post(url, json=request, headers=headers, timeout=(20, 240))
    response.raise_for_status()
    envelope = response.json()
    choice = envelope["choices"][0]
    content = choice["message"]["content"].strip()
    if choice.get("finish_reason") == "length":
        raise RuntimeError("Ответ модели обрезан по лимиту токенов")
    parsed = validated_answer(stage, content, payload)
    record = {
        "provider": provider,
        "requested_model": model,
        "actual_model": model if provider == "local_mistral" else envelope.get("model", model),
        "response_id": envelope.get("id"),
        "usage": envelope.get("usage"),
        "input_sha256": digest,
        "content": content,
    }
    save_json(filename, record)
    return parsed, record


def evaluate_features(ideas):
    rows = []
    for idea in ideas:
        _, usefulness, feasibility, reason = FEATURES.get(
            idea["id"], (idea["name"], 2, 2, "Нужна ручная проверка формулы и её предпосылок")
        )
        rows.append({
            **idea, "usefulness": usefulness, "feasibility": feasibility, "assessment": reason,
        })
    return (pd.DataFrame(rows)
            .sort_values(["usefulness", "feasibility"], ascending=False, kind="stable")
            .reset_index(drop=True))


def implement_feature(table, name, spec):
    amount = table[spec["amount"]]
    if name in {"category_avg_amount", "category_amount_ratio"}:
        mean_by_category = amount.groupby(table[CATEGORY]).transform("mean")
        if name == "category_amount_ratio":
            return amount.div(mean_by_category.where(mean_by_category.ne(0)))
        return mean_by_category
    if name == "age_band":
        return pd.cut(table["Age"], [0, 29, 44, 59, float("inf")],
                      labels=["до 29", "30–44", "45–59", "60+"])
    if name == "is_weekend":
        return table[spec["date"]].dt.dayofweek.astype("Int64").ge(5)
    if name == "purchase_month":
        return table[spec["date"]].dt.month.astype("Int64")
    if name == "amount_per_unit":
        quantity = table[spec["quantity"]]
        return amount.div(quantity.where(quantity.gt(0)))
    if name == "payment_method_spend_ratio":
        overall_mean = amount.mean()
        return amount.groupby(table["Payment Method"]).transform("mean").div(
            overall_mean if overall_mean else float("nan")
        )
    if name == "brand_average_rating":
        return table.groupby("Brand")[RATING].transform("mean")
    if name == "repeat_buyer":
        return table["Previous Purchases"].astype("Int64").gt(0)
    if name == "high_rating":
        return table[RATING].astype("Float64").ge(4)
    raise ValueError(f"Неизвестный признак {name}")


def test_hypothesis(table, sample, hypothesis, spec):
    x, y = hypothesis["x"], hypothesis["y"]
    holdout = table.loc[~table[CUSTOMER].isin(sample[CUSTOMER])]
    ordered = table.sort_values(spec["date"], kind="stable") if spec["date"] else table
    rows = []
    for scope, data in [("sample", sample), ("full", table),
                        ("holdout_customers", holdout),
                        ("one_row_per_customer", ordered.drop_duplicates(CUSTOMER))]:
        pairs = data[[x, y]].dropna()
        result = stats.spearmanr(pairs[x], pairs[y], alternative="two-sided")
        rows.append({
            "scope": scope, "x": x, "y": y, "n_pairs": len(pairs),
            "rho": float(result.statistic), "p": float(result.pvalue),
            "reject_h0": bool(result.pvalue < ALPHA),
        })
    return pd.DataFrame(rows)
