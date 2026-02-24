"""Game screen — question display, input, live stats."""
import time
import streamlit as st
from services.game_service import GameService
from ui.components import (render_css, render_question_box, render_feedback_correct,
                            render_feedback_wrong, render_live_stats, render_timer,
                            render_progress_bar, render_hint, render_difficulty_badge,
                            render_divider)
from core.timer import format_time
from config import DIFFICULTY_CONFIG
from utils.validator import is_valid_answer


def _inject_autofocus_and_disable_autocomplete():
    """Focus the answer input and disable browser autocomplete/history dropdown."""
    st.components.v1.html("""
    <script>
    (function tryFocus() {
        var inputs = window.parent.document.querySelectorAll(
            'input[type="text"], input:not([type])'
        );
        if (inputs.length > 0) {
            var target = inputs[0];

            // Disable autocomplete dropdown completely
            target.setAttribute('autocomplete', 'off');
            target.setAttribute('autocorrect', 'off');
            target.setAttribute('autocapitalize', 'off');
            target.setAttribute('spellcheck', 'false');
            target.setAttribute('data-form-type', 'other');
            target.setAttribute('data-lpignore', 'true');

            // Focus and scroll into view
            target.focus();
            target.scrollIntoView({ behavior: 'smooth', block: 'center' });
        } else {
            setTimeout(tryFocus, 80);
        }
    })();
    </script>
    """, height=0)


def render_game():
    render_css()

    # ── Init game service ────────────────────────────
    if "game_service" not in st.session_state:
        gs = GameService(
            difficulty=st.session_state.difficulty,
            total_questions=st.session_state.num_questions,
            adaptive=st.session_state.get("adaptive", False),
        )
        gs.start_session()
        st.session_state.game_service = gs
        st.session_state.current_q = gs.get_next_question()
        st.session_state.feedback = None
        st.session_state.show_hint = False
        st.session_state.answer_submitted = False

    gs: GameService = st.session_state.game_service

    # ── Check completion ─────────────────────────────
    if gs.is_complete():
        st.session_state.game_complete = True
        st.session_state.game_started = False
        st.rerun()
        return

    q = st.session_state.current_q
    if q is None:
        st.session_state.game_complete = True
        st.session_state.game_started = False
        st.rerun()
        return

    elapsed = gs.get_total_elapsed()
    done = gs.questions_done()
    total = gs.total_questions
    live = gs.live_stats()

    # ── TOP BAR ──────────────────────────────────────
    top_left, top_mid, top_right = st.columns([3, 2, 1])

    with top_left:
        diff = st.session_state.difficulty
        cfg = DIFFICULTY_CONFIG[diff]
        st.markdown(f"""
        <div style='display:flex; align-items:center; gap:12px;'>
          <div style='font-family:Syne; font-size:1.3rem; font-weight:700;'>AptitudeX</div>
          <span style='color:{cfg["color"]}; background:{cfg["color"]}18;
            border:1px solid {cfg["color"]}40; padding:2px 10px;
            border-radius:20px; font-family:JetBrains Mono; font-size:0.72rem; font-weight:700;'>
            {cfg["icon"]} {diff.upper()}
          </span>
        </div>
        <div style='color:#6B7280; font-size:0.8rem; margin-top:4px; font-family:JetBrains Mono;'>
          {st.session_state.player_name}
        </div>
        """, unsafe_allow_html=True)

    with top_mid:
        render_timer(elapsed)

    with top_right:
        if st.button("Quit", key="quit_btn"):
            st.session_state.game_complete = True
            st.session_state.game_started = False
            st.rerun()

    render_divider()

    # ── PROGRESS ─────────────────────────────────────
    render_progress_bar(done, total)

    # ── LIVE STATS ────────────────────────────────────
    render_live_stats(live, elapsed)

    render_divider()

    # ── QUESTION ─────────────────────────────────────
    render_question_box(q["question"], done + 1, total, q.get("topic", ""))

    # ── FEEDBACK from previous submission ────────────
    fb = st.session_state.get("feedback")
    if fb is not None:
        if fb["correct"]:
            render_feedback_correct(fb["correct_answer"])
        else:
            render_feedback_wrong(fb["correct_answer"], fb["user_answer"])

    render_divider()

    # ── ANSWER INPUT (Enter key via st.form) ──────────
    st.markdown("""
    <div style='font-size:0.8rem; color:#6B7280; margin-bottom:6px;
      font-family:JetBrains Mono; letter-spacing:0.05em;'>
      YOUR ANSWER &mdash; Press <b style='color:#38BDF8;'>Enter</b> or click Submit
    </div>
    """, unsafe_allow_html=True)

    with st.form(key=f"answer_form_{done}", clear_on_submit=True):
        answer_col, btn_col = st.columns([5, 1])
        with answer_col:
            user_input = st.text_input(
                "Your Answer",
                key=f"answer_input_{done}",
                placeholder="Type your answer here...",
                label_visibility="collapsed",
            )
        with btn_col:
            st.markdown("<div style='margin-top:2px;'></div>", unsafe_allow_html=True)
            submit = st.form_submit_button(
                "Submit", use_container_width=True, type="primary"
            )

    # ── AUTO-FOCUS + DISABLE AUTOCOMPLETE ────────────
    _inject_autofocus_and_disable_autocomplete()

    # ── Hint + Skip outside the form ─────────────────
    hint_col, skip_col = st.columns([1, 1])
    with hint_col:
        if st.button("Hint", key=f"hint_{done}", use_container_width=True):
            st.session_state.show_hint = not st.session_state.get("show_hint", False)
            st.rerun()
    with skip_col:
        skip = st.button("Skip", key=f"skip_btn_{done}", use_container_width=True)

    if st.session_state.get("show_hint") and q.get("hint"):
        render_hint(q["hint"])

    # ── HANDLE SUBMISSION ─────────────────────────────
    if submit and user_input.strip():
        result = gs.submit_answer(user_input.strip())
        st.session_state.feedback = result
        st.session_state.show_hint = False

        if gs.is_complete():
            st.session_state.game_complete = True
            st.session_state.game_started = False
            from core.scoring import calculate_score
            from services.leaderboard_service import save_entry
            score_data = calculate_score(gs.results, st.session_state.difficulty)
            save_entry(
                st.session_state.player_name,
                score_data["final_score"],
                st.session_state.difficulty,
                score_data["accuracy"],
                score_data["speed_qpm"],
                score_data["total_time"],
            )
            st.session_state.score_data = score_data
            st.session_state.results = gs.results
            st.rerun()
        else:
            st.session_state.current_q = gs.get_next_question()
            st.rerun()

    # ── HANDLE SKIP ───────────────────────────────────
    if skip:
        result = gs.submit_answer("")
        result["user_answer"] = "(skipped)"
        result["correct"] = False
        gs.results[-1] = result
        st.session_state.feedback = result
        st.session_state.show_hint = False
        if gs.is_complete():
            st.session_state.game_complete = True
            st.session_state.game_started = False
            from core.scoring import calculate_score
            from services.leaderboard_service import save_entry
            score_data = calculate_score(gs.results, st.session_state.difficulty)
            save_entry(st.session_state.player_name, score_data["final_score"],
                       st.session_state.difficulty, score_data["accuracy"],
                       score_data["speed_qpm"], score_data["total_time"])
            st.session_state.score_data = score_data
            st.session_state.results = gs.results
        else:
            st.session_state.current_q = gs.get_next_question()
        st.rerun()

    # Auto-refresh for live timer
    time.sleep(0.05)
    st.rerun()