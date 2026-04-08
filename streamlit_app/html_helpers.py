def color_risk(val):
    if val == "high":
        return "color: #b42318; background-color: #fde8e8; font-weight: 600;"
    elif val == "medium":
        return "color: #b54708; background-color: #fff7e6; font-weight: 600;"
    elif val == "low":
        return "color: #1b5e20; background-color: #e8f5e9; font-weight: 600;"
    return ""

def risk_badge_html(label: str) -> str:
    colors = {
        "high": ("#fde8e8", "#b42318"),
        "medium": ("#fff7e6", "#b54708"),
        "low": ("#e8f5e9", "#1b5e20"),
    }
    bg, fg = colors.get(label, ("#eeeeee", "#333333"))
    return f"""
    <span style="
        background:{bg};
        color:{fg};
        padding:4px 10px;
        border-radius:999px;
        font-size:12px;
        font-weight:600;
        display:inline-block;
    ">{label}</span>
    """

def padding():
    return """
<style>
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}
[data-testid="stMetric"] {
    background: #ffffff;
    border: 1px solid #e6e6e6;
    padding: 12px;
    border-radius: 12px;
}
</style>
"""

def metric_card_html(label: str, value, bg: str = "#ffffff", fg: str = "#1f2937") -> str:
    return f"""
    <div style="
        background:{bg};
        color:{fg};
        border:1px solid #e5e7eb;
        border-radius:14px;
        padding:16px 18px;
        min-height:92px;
        display:flex;
        flex-direction:column;
        justify-content:center;
    ">
        <div style="font-size:13px; opacity:0.85; margin-bottom:8px;">{label}</div>
        <div style="font-size:20px; font-weight:700;">{value}</div>
    </div>
    """