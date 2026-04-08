import requests
import pandas as pd
import streamlit as st
from html_helpers import color_risk, risk_badge_html, padding, metric_card_html


BACKEND_URL = "https://promisekeeper-backend-1064077904359.us-central1.run.app/" #"http://127.0.0.1:8080"

st.set_page_config(page_title="PromiseKeeper", 
                    page_icon="📌",
                    layout="wide",
                    initial_sidebar_state="expanded")
pad = padding()
st.markdown(pad, unsafe_allow_html=True)


st.title("PromiseKeeper")
st.caption("Multi-Agent Commitment Orchestrator")
st.markdown(
    """
    PromiseKeeper detects commitments across notes, tasks, and calendar signals,
    stores them in a structured promise ledger, flags execution risk, and builds a realistic weekly plan.
    """
)

if "user_id" not in st.session_state:
    st.session_state.user_id = "demo-user-1"

if "title" not in st.session_state:
    st.session_state.title = "Weekly Product Sync"

if "text" not in st.session_state:
    st.session_state.text = (
        "I will send the revised architecture deck by Thursday.\n"
        "Follow up with Priya next week on integration blockers.\n"
        "Block 2 hours for hackathon demo prep.\n"
        "Share the risk update with the team before Friday.\n"
        "Prepare questions for the mentor review on Monday.\n"
        "I should clean up the API docs soon.\n"
        "Need to confirm judging criteria with the program team.\n"
        "Schedule 30 minutes to rehearse the demo."
    )

def post_json(path: str, payload: dict):
    return requests.post(f"{BACKEND_URL}{path}", json=payload, timeout=60)

def post_params(path: str, params: dict):
    return requests.post(f"{BACKEND_URL}{path}", params=params, timeout=60)

def get_with_params(path: str, params: dict):
    return requests.get(f"{BACKEND_URL}{path}", params=params, timeout=60)

with st.sidebar:
    st.header("Demo Controls")
    st.session_state.user_id = st.text_input("User ID", value=st.session_state.user_id)
    st.session_state.title = st.text_input("Note Title", value=st.session_state.title)
    st.session_state.text = st.text_area("Notes", value=st.session_state.text, height=250)

    st.markdown("### How to use")
    st.info(
            "1. Ingest Notes to extract commitments.\n"
            "2. Refresh Dashboard to load the current promise ledger.\n"
            "3. Analyze Risk to identify likely slippage.\n"
            "4. Build Weekly Plan to generate execution recommendations.\n"
            "5. Reset Demo if reusing the same user ID."
        )

    st.markdown("### What each action does")
    st.info(
        "*Ingest Notes*: saves the note, extracts commitments, and refreshes dashboard + risk.\n\n"
        "*Load Dashboard*: refreshes the current promise ledger view.\n\n"
        "*Load Risk Report*: analyzes likely slippage, missing tasks, and unscheduled commitments.\n\n"
        "*Generate Weekly Plan*: creates an execution plan using scheduled and unscheduled commitments.\n\n"
        "*Reset Demo*: deletes notes and commitments for the current user ID only."
    )

    if st.button("Ingest Notes", use_container_width=True):
        try:
            payload = {
                "user_id": st.session_state.user_id,
                "title": st.session_state.title,
                "text": st.session_state.text,
            }
            resp = post_json("/ingest-notes", payload)
            if resp.ok:
                st.session_state.ingest_result = resp.json()

                dash_resp = get_with_params("/dashboard", {"user_id": st.session_state.user_id})
                if dash_resp.ok:
                    st.session_state.dashboard = dash_resp.json()

                risk_resp = get_with_params("/risk-report", {"user_id": st.session_state.user_id})
                if risk_resp.ok:
                    st.session_state.risk_report = risk_resp.json()

                st.session_state.weekly_plan = None
                st.success("Notes Ingested, commitments extracted, overview and risk report refreshed.")
            else:
                st.error(resp.text)
        except Exception as e:
            st.error(f"Ingest failed: {e}")
    st.warning("If you ingest the same note twice for the same user ID, duplicate commitments will be created unless you reset first.")

    if st.button("Load Dashboard", use_container_width=True):
        try:
            resp = get_with_params("/dashboard", {"user_id": st.session_state.user_id})
            if resp.ok:
                st.session_state.dashboard = resp.json()
            else:
                st.error(resp.text)
        except Exception as e:
            st.error(f"Dashboard failed: {e}")

    if st.button("Load Risk Report", use_container_width=True):
        try:
            resp = get_with_params("/risk-report", {"user_id": st.session_state.user_id})
            if resp.ok:
                st.session_state.risk_report = resp.json()
            else:
                st.error(resp.text)
        except Exception as e:
            st.error(f"Risk report failed: {e}")

    if st.button("Generate Weekly Plan", use_container_width=True):
        try:
            payload = {"user_id": st.session_state.user_id}
            resp = post_json("/plan-week", payload)
            if resp.ok:
                st.session_state.weekly_plan = resp.json()
            else:
                st.error(resp.text)
        except Exception as e:
            st.error(f"Plan generation failed: {e}")

    if st.button("Reset Demo", use_container_width=True):
        try:
            resp = post_params("/reset-demo", {"user_id": st.session_state.user_id})
            if resp.ok:
                    st.session_state.ingest_result = None
                    st.session_state.dashboard = None
                    st.session_state.risk_report = None
                    st.session_state.weekly_plan = None
                    st.success("Demo data reset.")
            else:
                st.error(resp.text)
        except Exception as e:
            st.error(f"Reset failed: {e}")
    st.info("Reset deletes notes and commitments only for the current user ID.")

tab1, tab2, tab3 = st.tabs(["Overview", "Risk Report", "Weekly Plan"])

with tab1:
    ## Summary
    st.subheader("Overview")
    dashboard = st.session_state.get("dashboard")
    if dashboard and "summary" in dashboard:
        summary = dashboard["summary"]
        c1, c2, c3, c4, c5 = st.columns(5)
        with c1:
            st.markdown(metric_card_html("Total", summary.get("total", 0)), unsafe_allow_html=True)
        with c2:
            st.markdown(metric_card_html("High Risk", summary.get("high_risk", 0), bg="#fde8e8", fg="#b42318"), unsafe_allow_html=True)
        with c3:
            st.markdown(metric_card_html("Medium Risk", summary.get("medium_risk", 0), bg="#fff7e6", fg="#b54708"), unsafe_allow_html=True)
        with c4:
            st.markdown(metric_card_html("Unscheduled", summary.get("unscheduled", 0), bg="#fff8db", fg="#8a6d1d"), unsafe_allow_html=True)
        with c5:
            st.markdown(metric_card_html("Missing Tasks", summary.get("missing_tasks", 0)), unsafe_allow_html=True)
        st.write('')
        total = summary.get("total", 0)
        high_risk = summary.get("high_risk", 0)
        unscheduled = summary.get("unscheduled", 0)


        missing_tasks = summary.get("missing_tasks", 0)

        if total == 0:
            st.info("No commitments loaded yet. Start by ingesting notes.")
        elif high_risk > 0:
            st.info(f"{high_risk} commitments are at high risk. {unscheduled} are unscheduled and {missing_tasks} are missing linked tasks.")
        elif unscheduled > 0 or missing_tasks > 0:
            st.info(f"{unscheduled} commitments unscheduled and {missing_tasks} are missing linked tasks.")
        else:
            st.success("All commitments appear scheduled and under control.")
    else:
        st.info("Load dashboard to see summary metrics.")
    ## Commitments
    st.subheader("Current Commitments")
    dashboard = st.session_state.get("dashboard")
    if dashboard and dashboard.get("commitments"):
        ordered = sorted(
                    dashboard["commitments"],
                    key=lambda c: (
                        {"high": 0, "medium": 1, "low": 2}.get(c.get("risk_label"), 3),
                        c.get("scheduled") is True
                    )
                )
        rows = []
        for c in ordered:
            rows.append({
                "Title": c.get("title"),
                "Deadline": c.get("deadline"),
                "Task": c.get("task_ref") or "Missing",
                "Scheduled": c.get("scheduled"),
                "Risk": c.get("risk_label"),
                "Risk Score": c.get("risk_score"),
                "Evidence": (c.get("evidence_snippet") or "")[:60],
            })
        st.dataframe(pd.DataFrame(rows), use_container_width=True)
    else:
        st.info("No commitments loaded yet.")

    ingest_result = st.session_state.get("ingest_result")
    if ingest_result:
        with st.expander("Technical details: latest ingest result"):
            st.json(ingest_result)



with tab2:
    st.subheader("Risk Report")
    risk_report = st.session_state.get("risk_report")
    if risk_report:
        c1, c2, c3, c4 = st.columns(4)
        with c1:
            st.markdown(metric_card_html("High Risk", risk_report["summary"].get("high_risk_count", 0), bg="#fde8e8", fg="#b42318"), unsafe_allow_html=True)
        with c2:
            st.markdown(metric_card_html("Medium Risk", risk_report["summary"].get("medium_risk_count", 0), bg="#fff7e6", fg="#b54708"), unsafe_allow_html=True)
        with c3:
            st.markdown(metric_card_html("Unscheduled", risk_report["summary"].get("unscheduled_count", 0), bg="#fff8db", fg="#8a6d1d"), unsafe_allow_html=True)
        with c4:
            st.markdown(metric_card_html("Missing Tasks", risk_report["summary"].get("missing_task_count", 0)), unsafe_allow_html=True)

        st.markdown("### Medium / High Risk Items")
        risk_rows = []
        for c in risk_report.get("high_risk", []) + risk_report.get("medium_risk", []):
            risk_rows.append({
                "Title": c.get("title"),
                "Risk": c.get("risk_label"),
                "Score": c.get("risk_score"),
                "Scheduled": c.get("scheduled"),
                "Task": c.get("task_ref") or "Missing",
            })
        if risk_rows:
            st.dataframe(pd.DataFrame(risk_rows).style.map(color_risk, subset=["Risk"]), use_container_width=True)
        else:
            st.success("No medium or high risk items.")

        with st.expander("Technical details: risk report JSON"):
            st.json(risk_report)
    else:
        st.info("Load risk report to view it here.")

with tab3:
    st.subheader("Weekly Plan")
    weekly_plan = st.session_state.get("weekly_plan")
    if weekly_plan:
        st.markdown("### Scheduled Work")
        if weekly_plan.get("plan"):
            for item in weekly_plan["plan"]:
                slot = item.get("suggested_slot")
                slot_text = "Not set"
                if slot:
                    slot_text = f'{slot.get("start")} → {slot.get("end")}'

                st.markdown(
                    f"""
                    <div style="
                        border:1px solid #e6e6e6;
                        border-radius:12px;
                        padding:14px 16px;
                        margin-bottom:12px;
                        background:#ffffff;
                    ">
                        <div style="display:flex; justify-content:space-between; align-items:center; gap:12px;">
                            <div style="font-weight:600; font-size:15px;">{item.get("title")}</div>
                            <div>{risk_badge_html(item.get("risk_label"))}</div>
                        </div>
                        <div style="margin-top:10px; color:#555; font-size:13px;">
                            <strong>Score:</strong> {item.get("risk_score")}
                        </div>
                        <div style="margin-top:6px; color:#555; font-size:13px;">
                            <strong>Deadline:</strong> {item.get("deadline") or "None"}
                        </div>
                        <div style="margin-top:6px; color:#555; font-size:13px;">
                            <strong>Scheduled slot:</strong> {slot_text}
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
        else:
            st.info("No scheduled work available yet.")

        st.markdown("### Unscheduled")
        unscheduled = weekly_plan.get("unscheduled", [])
        unscheduled = sorted(
            unscheduled,
            key=lambda x: {"high": 0, "medium": 1, "low": 2}.get(x.get("risk_label"), 3)
        )
        if unscheduled:
            high_unscheduled = sum(1 for x in unscheduled if x.get("risk_label") == "high")
            if high_unscheduled > 0:
                st.error(f"{high_unscheduled} unscheduled commitments are high risk.")
            st.dataframe(pd.DataFrame(unscheduled), use_container_width=True)
        else:
            st.success("No unscheduled commitments.")

        st.markdown("### Tradeoffs")
        for item in weekly_plan.get("tradeoffs", []):
            st.write(f"• {item}")

        with st.expander("Technical details: weekly plan JSON"):
            st.json(weekly_plan)
    else:
        st.info("Generate weekly plan to view it here.")