"""Reusable UI components for AptitudeX."""
import streamlit as st
from config import DIFFICULTY_CONFIG
from core.timer import format_time


def render_css():
    with open("assets/styles.css", "r", encoding="utf-8") as f:
        css = f.read()
    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)


def render_header(title: str, subtitle: str = ""):
    st.markdown(f"""
    <div style='margin-bottom: 8px;'>
      <div class='ax-hero-title'>{title}</div>
      {f"<div class='ax-hero-sub'>{subtitle}</div>" if subtitle else ""}
    </div>
    """, unsafe_allow_html=True)


def render_difficulty_badge(difficulty: str):
    color = DIFFICULTY_CONFIG[difficulty]["color"]
    icon = DIFFICULTY_CONFIG[difficulty]["icon"]
    st.markdown(f"""
    <span class='diff-badge' style='color:{color}; border-color:{color};
      background: {color}18; border-radius:20px; padding:3px 12px;
      font-family: JetBrains Mono; font-size:0.75rem; font-weight:700;'>
      {icon} {difficulty.upper()}
    </span>
    """, unsafe_allow_html=True)


def render_question_box(question_text: str, q_num: int, total: int, topic: str):
    st.markdown(f"""
    <div class='ax-question ax-fadein'>
      <div style='display:flex; justify-content:space-between; align-items:center; margin-bottom:16px;'>
        <span class='ax-q-counter'>Q {q_num} of {total}</span>
        <span style='font-size:0.78rem; color:#6B7280; font-family: JetBrains Mono;
          background:#ffffff08; padding:3px 10px; border-radius:20px;'>{topic}</span>
      </div>
      <div style='font-size:1.1rem; line-height:1.75; color:#E8EAFF;'>{question_text}</div>
    </div>
    """, unsafe_allow_html=True)


def render_feedback_correct(correct_answer):
    st.markdown(f"""
    <div class='feedback-correct'>
      ✅ Correct! &nbsp;<span style='font-weight:400; font-size:0.9rem;
        opacity:0.8;'>Answer: {correct_answer}</span>
    </div>
    """, unsafe_allow_html=True)


def render_feedback_wrong(correct_answer, user_answer):
    st.markdown(f"""
    <div class='feedback-wrong'>
      ❌ Incorrect! &nbsp;<span style='font-weight:400; font-size:0.9rem; opacity:0.8;'>
        Your answer: <b>{user_answer}</b> &nbsp;|&nbsp; Correct: <b>{correct_answer}</b>
      </span>
    </div>
    """, unsafe_allow_html=True)


def render_live_stats(stats: dict, elapsed: float):
    acc_color = "#00FFB3" if stats["accuracy"] >= 70 else ("#FFB347" if stats["accuracy"] >= 50 else "#FF4D6D")
    st.markdown(f"""
    <div class='stat-grid'>
      <div class='stat-box'>
        <span class='stat-value' style='color:#38BDF8;'>{stats["attempted"]}</span>
        <span class='stat-label'>Attempted</span>
      </div>
      <div class='stat-box'>
        <span class='stat-value' style='color:#00FFB3;'>{stats["correct"]}</span>
        <span class='stat-label'>Correct</span>
      </div>
      <div class='stat-box'>
        <span class='stat-value' style='color:#FF4D6D;'>{stats["incorrect"]}</span>
        <span class='stat-label'>Wrong</span>
      </div>
      <div class='stat-box'>
        <span class='stat-value' style='color:{acc_color};'>{stats["accuracy"]}%</span>
        <span class='stat-label'>Accuracy</span>
      </div>
      <div class='stat-box'>
        <span class='stat-value' style='color:#A855F7;'>{stats["speed_qpm"]}</span>
        <span class='stat-label'>Q/min</span>
      </div>
    </div>
    """, unsafe_allow_html=True)


def render_timer(elapsed: float, limit_per_q: int = None):
    t = format_time(elapsed)
    css_class = "ax-timer"
    st.markdown(f"<div class='{css_class}'>⏱ {t}</div>", unsafe_allow_html=True)


def render_progress_bar(done: int, total: int):
    pct = int(done / total * 100) if total > 0 else 0
    st.markdown(f"""
    <div>
      <div class='ax-progress-outer'>
        <div class='ax-progress-inner' style='width:{pct}%;'></div>
      </div>
      <div style='text-align:right; font-size:0.75rem; color:#6B7280;
        font-family: JetBrains Mono; margin-top:4px;'>{pct}% complete</div>
    </div>
    """, unsafe_allow_html=True)


def render_hint(hint_text: str):
    st.markdown(f"<div class='ax-hint'>💡 {hint_text}</div>", unsafe_allow_html=True)


def render_divider():
    st.markdown("<hr class='ax-divider'>", unsafe_allow_html=True)