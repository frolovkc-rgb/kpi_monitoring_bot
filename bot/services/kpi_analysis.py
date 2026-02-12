import pandas as pd

def analyze_kpis(df: pd.DataFrame, thresholds: dict) -> str:
    required_cols = {"date", "source", "clicks", "conversions", "cost"}
    if not required_cols.issubset(df.columns):
        return "❌ В файле должны быть колонки: date, source, clicks, conversions, cost"

    df["date"] = pd.to_datetime(df["date"])
    df = df.sort_values("date")

    df["cr"] = df["conversions"] / df["clicks"].replace(0, pd.NA)
    df["cac"] = df["cost"] / df["conversions"].replace(0, pd.NA)

    latest = df.iloc[-1]
    prev_day = df.iloc[-2] if len(df) > 1 else None

    lines = [
        "📈 KPI отчёт (последний день):",
        f"Источник: {latest['source']}",
        f"Дата: {latest['date'].date()}",
        f"CR: {latest['cr']:.2%}",
        f"CAC: ${latest['cac']:.2f}"
    ]

    if prev_day is not None:
        cr_change = (latest["cr"] - prev_day["cr"]) / prev_day["cr"] * 100
        cac_change = (latest["cac"] - prev_day["cac"]) / prev_day["cac"] * 100

        lines.append("\n📊 Изменения к вчерашнему дню:")
        lines.append(f"CR: {cr_change:+.1f}%")
        lines.append(f"CAC: {cac_change:+.1f}%")

        alerts = []
        if cr_change < -thresholds.get("cr_drop_pct", 20):
            alerts.append("🔴 Падение CR превышает порог!")
        if cac_change > thresholds.get("cac_growth_pct", 25):
            alerts.append("🔴 Рост CAC превышает порог!")

        if alerts:
            lines.append("\n🚨 АЛЕРТЫ:")
            lines.extend(alerts)
        else:
            lines.append("\n✅ Критичных отклонений нет.")

    return "\n".join(lines)