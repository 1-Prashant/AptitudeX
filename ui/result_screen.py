"""Result screen — final performance report with charts."""
import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
from core.scoring import calculate_score
from core.timer import format_time
from ui.components import render_css, render_divider
from utils.helpers import get_badge, format_answer_display
from config import DIFFICULTY_CONFIG


def render_result():
    render_css()

    results = st.session_state.get("results", [])
    difficulty = st.session_state.get("difficulty", "Easy")
    player_name = st.session_state.get("player_name", "Anonymous")

    if not results:
        st.warning("No results found.")
        return

    # Get or compute score data
    sd = st.session_state.get("score_data") or calculate_score(results, difficulty)
    cfg = DIFFICULTY_CONFIG[difficulty]

    # ── HEADER ───────────────────────────────────────
    st.markdown(f"""
    <div style='text-align:center; padding: 20px 0 10px;'>
      <div style='font-family:Syne; font-size:0.9rem; color:#6B7280; letter-spacing:0.15em;
        text-transform:uppercase; margin-bottom:8px;'>SESSION COMPLETE</div>
      <div style='font-family:Syne; font-size:2.8rem; font-weight:800; color:#F0F2FF;
        line-height:1.1;'>{player_name}</div>
      <div style='color:{cfg["color"]}; font-family:JetBrains Mono; margin-top:6px;'>
        {cfg["icon"]} {difficulty} · {get_badge(sd["final_score"])}
      </div>
    </div>
    """, unsafe_allow_html=True)

    render_divider()

    # ── SCORE SPOTLIGHT ───────────────────────────────
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        score_color = "#00FFB3" if sd["accuracy"] >= 75 else ("#FFB347" if sd["accuracy"] >= 50 else "#FF4D6D")
        st.markdown(f"""
        <div style='text-align:center; padding:24px; background:#111318;
          border:2px solid {score_color}30; border-radius:20px;'>
          <div style='font-family:JetBrains Mono; font-size:0.75rem; color:#6B7280;
            letter-spacing:0.15em; text-transform:uppercase;'>FINAL SCORE</div>
          <div style='font-family:Syne; font-size:4rem; font-weight:800;
            color:{score_color}; text-shadow:0 0 30px {score_color}50; line-height:1;'>
            {sd["final_score"]}
          </div>
          <div style='color:#6B7280; font-size:0.8rem; margin-top:4px; font-family:JetBrains Mono;'>
            {sd["correct"]}/{sd["total"]} correct · {format_time(sd["total_time"])} total
          </div>
        </div>
        """, unsafe_allow_html=True)

    render_divider()

    # ── PROFILE BANNER ────────────────────────────────
    st.markdown(f"""
    <div style='background:{sd["profile_color"]}12; border:1px solid {sd["profile_color"]}40;
      border-radius:14px; padding:18px 24px; text-align:center; margin-bottom:16px;'>
      <div style='font-family:Syne; font-size:1.4rem; font-weight:700;
        color:{sd["profile_color"]};'>{sd["profile"]}</div>
      <div style='color:#9CA3AF; font-size:0.9rem; margin-top:6px;'>{sd["profile_msg"]}</div>
    </div>
    """, unsafe_allow_html=True)

    # ── STATS GRID ────────────────────────────────────
    stats = [
        ("Total Questions", sd["total"], "#38BDF8"),
        ("Correct", sd["correct"], "#00FFB3"),
        ("Incorrect", sd["incorrect"], "#FF4D6D"),
        ("Accuracy", f"{sd['accuracy']}%", "#FFD166"),
        ("Total Time", format_time(sd["total_time"]), "#A855F7"),
        ("Avg Time/Q", f"{sd['avg_time']}s", "#FB923C"),
        ("Speed (Q/min)", sd["speed_qpm"], "#34D399"),
        ("Score Multiplier", f"×{DIFFICULTY_CONFIG[difficulty]['score_multiplier']}", cfg["color"]),
    ]

    cols = st.columns(4)
    for i, (label, value, color) in enumerate(stats):
        with cols[i % 4]:
            st.markdown(f"""
            <div style='background:#111318; border:1px solid #ffffff10; border-radius:12px;
              padding:16px; text-align:center; margin-bottom:10px;'>
              <div style='font-family:JetBrains Mono; font-size:1.6rem; font-weight:700;
                color:{color};'>{value}</div>
              <div style='font-size:0.72rem; color:#6B7280; text-transform:uppercase;
                letter-spacing:0.08em; margin-top:4px;'>{label}</div>
            </div>
            """, unsafe_allow_html=True)

    render_divider()

    # ── CHARTS ────────────────────────────────────────
    chart_col1, chart_col2 = st.columns(2)

    with chart_col1:
        # Accuracy donut
        fig_donut = go.Figure(go.Pie(
            values=[sd["correct"], sd["incorrect"]],
            labels=["Correct", "Incorrect"],
            hole=0.65,
            marker_colors=["#00FFB3", "#FF4D6D"],
            textinfo="none",
        ))
        fig_donut.update_layout(
            title=dict(text="Accuracy Breakdown", font=dict(color="#F0F2FF", size=14, family="Syne")),
            paper_bgcolor="#111318",
            plot_bgcolor="#111318",
            font=dict(color="#9CA3AF"),
            legend=dict(font=dict(color="#9CA3AF")),
            showlegend=True,
            height=280,
            margin=dict(t=50, b=20, l=20, r=20),
            annotations=[dict(text=f"{sd['accuracy']}%",
                              font=dict(size=28, color="#F0F2FF", family="JetBrains Mono"),
                              showarrow=False)],
        )
        st.plotly_chart(fig_donut, use_container_width=True)

    with chart_col2:
        # Per-question time bar
        q_times = [r["time_taken"] for r in results]
        q_colors = ["#00FFB3" if r["correct"] else "#FF4D6D" for r in results]
        fig_bar = go.Figure(go.Bar(
            x=list(range(1, len(q_times) + 1)),
            y=q_times,
            marker_color=q_colors,
        ))
        fig_bar.update_layout(
            title=dict(text="Time per Question (green=correct)", font=dict(color="#F0F2FF", size=14, family="Syne")),
            paper_bgcolor="#111318",
            plot_bgcolor="#0A0B0F",
            font=dict(color="#9CA3AF"),
            xaxis=dict(title="Question #", gridcolor="#1F2937"),
            yaxis=dict(title="Seconds", gridcolor="#1F2937"),
            height=280,
            margin=dict(t=50, b=40, l=40, r=20),
        )
        st.plotly_chart(fig_bar, use_container_width=True)

    # ── TOPIC PERFORMANCE ─────────────────────────────
    render_divider()
    st.markdown("<div style='font-family:Syne; font-size:1.1rem; font-weight:700; margin-bottom:12px;'>"
                "📊 Topic Performance</div>", unsafe_allow_html=True)

    topic_stats = sd.get("topic_stats", {})
    if topic_stats:
        topic_data = []
        for t, s in topic_stats.items():
            acc = round(s["correct"] / s["total"] * 100) if s["total"] > 0 else 0
            topic_data.append({"Topic": t, "Accuracy": acc, "Attempted": s["total"]})

        df = pd.DataFrame(topic_data).sort_values("Accuracy", ascending=True)
        fig_h = px.bar(df, x="Accuracy", y="Topic", orientation="h",
                       color="Accuracy",
                       color_continuous_scale=["#FF4D6D", "#FFB347", "#00FFB3"],
                       range_color=[0, 100])
        fig_h.update_layout(
            paper_bgcolor="#111318",
            plot_bgcolor="#0A0B0F",
            font=dict(color="#9CA3AF", family="JetBrains Mono"),
            coloraxis_showscale=False,
            height=max(200, len(topic_data) * 40),
            margin=dict(t=10, b=30, l=10, r=10),
            xaxis=dict(gridcolor="#1F2937", range=[0, 100]),
            yaxis=dict(gridcolor="#1F2937"),
        )
        st.plotly_chart(fig_h, use_container_width=True)

    # Strong/Weak topic pills
    if sd.get("strong_topics"):
        st.markdown("<div style='font-size:0.85rem; color:#9CA3AF; margin-bottom:6px;'>💪 Strong Topics:</div>",
                    unsafe_allow_html=True)
        pills = " ".join(f"<span class='topic-pill topic-strong'>{t}</span>" for t in sd["strong_topics"])
        st.markdown(pills, unsafe_allow_html=True)

    if sd.get("weak_topics"):
        st.markdown("<div style='font-size:0.85rem; color:#9CA3AF; margin:10px 0 6px;'>⚠️ Needs Work:</div>",
                    unsafe_allow_html=True)
        pills = " ".join(f"<span class='topic-pill topic-weak'>{t}</span>" for t in sd["weak_topics"])
        st.markdown(pills, unsafe_allow_html=True)

    # ── ANSWER REVIEW ─────────────────────────────────
    render_divider()
    with st.expander("📋 Review All Answers"):
        for i, r in enumerate(results):
            icon = "✅" if r["correct"] else "❌"
            color = "#00FFB3" if r["correct"] else "#FF4D6D"
            bg = "#00FFB308" if r["correct"] else "#FF4D6D08"
            st.markdown(f"""
            <div style='background:{bg}; border:1px solid {color}20;
              border-radius:8px; padding:12px 16px; margin-bottom:8px;'>
              <div style='font-size:0.7rem; color:#6B7280; font-family:JetBrains Mono;
                margin-bottom:6px;'>Q{i+1} · {r["topic"]} · {r["time_taken"]}s</div>
              <div style='font-size:0.9rem; color:#D1D5DB; margin-bottom:8px;'>{r["question"]}</div>
              <div style='display:flex; gap:20px; font-family:JetBrains Mono; font-size:0.85rem;'>
                <span>{icon} Your answer: <b style='color:{color};'>{r["user_answer"] or "(skipped)"}</b></span>
                <span style='color:#6B7280;'>Correct: <b style='color:#9CA3AF;'>{format_answer_display(r["correct_answer"])}</b></span>
              </div>
            </div>
            """, unsafe_allow_html=True)

    render_divider()

    # ── ACTION BUTTONS ────────────────────────────────
    col_a, col_b, col_c = st.columns(3)

    with col_a:
        if st.button("🔄  Play Again (Same)", use_container_width=True, type="primary"):
            _reset_game()
            st.rerun()

    with col_b:
        if st.button("🏠  Back to Home", use_container_width=True):
            for k in ["game_started", "game_complete", "results", "score_data",
                      "game_service", "current_q", "feedback"]:
                st.session_state.pop(k, None)
            st.rerun()

    with col_c:
        if st.button("⬆️  Try Harder Level", use_container_width=True):
            _bump_difficulty()
            st.rerun()


def _reset_game():
    for k in ["game_service", "current_q", "feedback", "show_hint", "score_data", "results"]:
        st.session_state.pop(k, None)
    st.session_state.game_started = True
    st.session_state.game_complete = False


def _bump_difficulty():
    from config import DIFFICULTY_LEVELS
    current = st.session_state.get("difficulty", "Easy")
    idx = DIFFICULTY_LEVELS.index(current)
    if idx < len(DIFFICULTY_LEVELS) - 1:
        st.session_state.difficulty = DIFFICULTY_LEVELS[idx + 1]
    for k in ["game_service", "current_q", "feedback", "show_hint", "score_data", "results"]:
        st.session_state.pop(k, None)
    st.session_state.game_started = True
    st.session_state.game_complete = False