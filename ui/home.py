"""Home screen — difficulty and question count selection."""
import streamlit as st
from config import DIFFICULTY_LEVELS, QUESTION_COUNTS, DIFFICULTY_CONFIG
from ui.components import render_css, render_divider


def render_home():
    render_css()

    # ── Hero ──────────────────────────────────────────
    st.markdown("""
    <div style='padding: 20px 0 10px 0;'>
      <div class='ax-hero-title'>AptitudeX</div>
      <div class='ax-hero-sub'>Placement Aptitude Simulator · Speed Trainer · Performance Analyzer</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div style='display:flex; gap:10px; margin: 16px 0; flex-wrap:wrap;'>
      <span style='background:#00FFB318; border:1px solid #00FFB340; color:#00FFB3;
        padding:4px 14px; border-radius:20px; font-size:0.78rem; font-family:JetBrains Mono;'>
        ⚡ Dynamic Questions
      </span>
      <span style='background:#38BDF818; border:1px solid #38BDF840; color:#38BDF8;
        padding:4px 14px; border-radius:20px; font-size:0.78rem; font-family:JetBrains Mono;'>
        🎯 4 Difficulty Levels
      </span>
      <span style='background:#A855F718; border:1px solid #A855F740; color:#A855F7;
        padding:4px 14px; border-radius:20px; font-size:0.78rem; font-family:JetBrains Mono;'>
        📊 Live Analytics
      </span>
      <span style='background:#FFB34718; border:1px solid #FFB34740; color:#FFB347;
        padding:4px 14px; border-radius:20px; font-size:0.78rem; font-family:JetBrains Mono;'>
        🏆 Leaderboard
      </span>
    </div>
    """, unsafe_allow_html=True)

    render_divider()

    # ── Difficulty selector ────────────────────────────
    st.markdown("<div style='font-family:Syne; font-size:1.1rem; font-weight:600; "
                "margin-bottom:12px;'>Select Difficulty</div>", unsafe_allow_html=True)

    cols = st.columns(4)
    selected_diff = st.session_state.get("selected_difficulty", "Easy")

    for i, diff in enumerate(DIFFICULTY_LEVELS):
        cfg = DIFFICULTY_CONFIG[diff]
        with cols[i]:
            selected = selected_diff == diff
            border_style = f"border: 2px solid {cfg['color']};" if selected else "border: 1px solid #ffffff15;"
            bg = f"background: {cfg['color']}12;" if selected else "background: #111318;"
            if st.button(f"{cfg['icon']} {diff}", key=f"diff_{diff}", use_container_width=True):
                st.session_state.selected_difficulty = diff
                st.rerun()
            st.markdown(f"""
            <div style='text-align:center; font-size:0.72rem; color:{cfg["color"] if selected else "#6B7280"};
              margin-top:-8px; margin-bottom:4px; font-family:JetBrains Mono;'>
              {cfg["description"]}
            </div>
            """, unsafe_allow_html=True)

    # Show selected difficulty details
    diff = st.session_state.get("selected_difficulty", "Easy")
    cfg = DIFFICULTY_CONFIG[diff]
    st.markdown(f"""
    <div style='background:{cfg["color"]}10; border:1px solid {cfg["color"]}30;
      border-radius:12px; padding:14px 20px; margin:12px 0;'>
      <span style='color:{cfg["color"]}; font-family:Syne; font-weight:700;'>
        {cfg["icon"]} {diff} Selected
      </span>
      <span style='color:#6B7280; font-size:0.85rem; margin-left:16px;'>
        Score multiplier: ×{cfg["score_multiplier"]} &nbsp;|&nbsp;
        Time limit: {cfg["time_limit_per_q"]}s/question
      </span>
    </div>
    """, unsafe_allow_html=True)

    render_divider()

    # ── Settings row ──────────────────────────────────
    col1, col2, col3 = st.columns([2, 2, 2])

    with col1:
        st.markdown("<div style='font-family:Syne; font-weight:600; margin-bottom:6px;'>Number of Questions</div>",
                    unsafe_allow_html=True)
        q_count = st.selectbox("Number of Questions", QUESTION_COUNTS, index=1,
                               label_visibility="collapsed", key="q_count_select")

    with col2:
        st.markdown("<div style='font-family:Syne; font-weight:600; margin-bottom:6px;'>Your Name</div>",
                    unsafe_allow_html=True)
        player_name = st.text_input("Your Name", placeholder="Enter name (optional)",
                                     label_visibility="collapsed", key="player_name_input")

    with col3:
        st.markdown("<div style='font-family:Syne; font-weight:600; margin-bottom:6px;'>Adaptive Mode</div>",
                    unsafe_allow_html=True)
        adaptive = st.toggle("Auto-adjust difficulty", value=False, key="adaptive_toggle")
        st.markdown("<div style='font-size:0.75rem; color:#6B7280;'>Difficulty adjusts based on your streaks</div>",
                    unsafe_allow_html=True)

    render_divider()

    # ── Start button ─────────────────────────────────
    col_start, col_lb = st.columns([3, 1])

    with col_start:
        if st.button("⚡  START SESSION", key="start_btn", use_container_width=True, type="primary"):
            st.session_state.game_started = True
            st.session_state.game_complete = False
            st.session_state.num_questions = q_count
            st.session_state.difficulty = diff
            # Read from widget key (player_name_input), store in separate key
            pname = st.session_state.get("player_name_input", "").strip()
            st.session_state.player_name = pname if pname else "Anonymous"
            st.session_state.adaptive = adaptive
            # Reset game state
            for key in ["game_service", "current_q", "feedback", "show_hint", "q_start_time"]:
                if key in st.session_state:
                    del st.session_state[key]
            st.rerun()

    with col_lb:
        if st.button("🏆  Leaderboard", key="lb_btn", use_container_width=True):
            st.session_state.show_leaderboard = True
            st.rerun()

    # ── Leaderboard ───────────────────────────────────
    if st.session_state.get("show_leaderboard"):
        _render_leaderboard()


def _render_leaderboard():
    from services.leaderboard_service import get_top
    render_divider()
    st.markdown("<div style='font-family:Syne; font-size:1.2rem; font-weight:700; "
                "margin-bottom:12px;'>🏆 Top Scores</div>", unsafe_allow_html=True)

    diff_filter = st.selectbox("Filter by difficulty", ["All"] + ["Easy", "Medium", "Hard", "Expert"],
                                key="lb_filter")
    entries = get_top(10, None if diff_filter == "All" else diff_filter)

    if not entries:
        st.markdown("<div style='color:#6B7280; font-family:JetBrains Mono;'>No scores yet. Be the first!</div>",
                    unsafe_allow_html=True)
        return

    medals = ["🥇", "🥈", "🥉"]
    for i, e in enumerate(entries):
        medal = medals[i] if i < 3 else f"#{i+1}"
        diff_color = DIFFICULTY_CONFIG.get(e.get("difficulty", "Easy"), {}).get("color", "#6B7280")
        st.markdown(f"""
        <div class='ax-lb-row'>
          <span style='font-size:1.1rem;'>{medal}</span>
          <span style='font-weight:600;'>{e["name"]}</span>
          <span style='color:{diff_color}; font-size:0.75rem;'>{e.get("difficulty","")}</span>
          <span style='color:#00FFB3;'>{e["score"]}</span>
          <span style='color:#6B7280;'>{e.get("accuracy",0)}%</span>
        </div>
        """, unsafe_allow_html=True)

    if st.button("Close Leaderboard"):
        st.session_state.show_leaderboard = False
        st.rerun()