import time
from functools import lru_cache
import streamlit as st

st.set_page_config(page_title="Recursion Countdown Studio", page_icon="⏱️", layout="centered")
st.title("⏱️ Recursion Countdown & Algorithm Studio")
st.caption("Visualize recursive depth, call stacks, and memoized algorithms.")

MAX_SAFE_LIMIT = 900

@lru_cache(maxsize=None)
def cached_fibonacci(n: int) -> int:
    if n <= 1:
        return n
    return cached_fibonacci(n - 1) + cached_fibonacci(n - 2)

def recursive_factorial(n: int, counter: list) -> int:
    counter[0] += 1
    if n <= 1:
        return 1
    return n * recursive_factorial(n - 1, counter)

def run_visual_countdown(number: int, delay: float, placeholder, logs: list, depth: int = 0):
    if number == 0:
        logs.append(f"{'&nbsp;' * (depth * 4)}🚀 **TIME'S UP!** (Total stack depth: {depth})")
        placeholder.markdown("<br>".join(logs), unsafe_allow_html=True)
        return

    badge = "🔴" if number <= 3 else ("🟡" if number <= 5 else "🔵")
    logs.append(f"{'&nbsp;' * (depth * 4)}{badge} **Countdown: {number}** *(Depth: {depth})*")
    placeholder.markdown("<br>".join(logs), unsafe_allow_html=True)
    time.sleep(delay)

    run_visual_countdown(number - 1, delay, placeholder, logs, depth + 1)

    logs.append(f"{'&nbsp;' * (depth * 4)}↩️ *Unwinding frame {number}*")
    placeholder.markdown("<br>".join(logs), unsafe_allow_html=True)
    time.sleep(delay * 0.3)

tab1, tab2 = st.tabs(["🚀 Visual Countdown", "🧮 Recursive Math Lab"])

with tab1:
    col1, col2 = st.columns(2)
    with col1:
        start_num = st.number_input("Starting Number", min_value=0, max_value=MAX_SAFE_LIMIT, value=5, step=1)
    with col2:
        step_delay = st.slider("Step Delay (seconds)", 0.0, 2.0, 0.5, 0.1)

    if st.button("▶️ Start Recursive Countdown", type="primary", use_container_width=True):
        output_box = st.empty()
        stack_logs = []
        run_visual_countdown(int(start_num), step_delay, output_box, stack_logs)

with tab2:
    st.subheader("Factorial & Memoized Fibonacci")
    algo = st.selectbox("Select Recursive Algorithm", ["Factorial (n!)", "Fibonacci with @lru_cache"])
    n_val = st.number_input("Enter value (n)", min_value=0, max_value=500, value=10, step=1)

    if st.button("⚡ Compute Recursively", use_container_width=True):
        if algo == "Factorial (n!)":
            if n_val > MAX_SAFE_LIMIT:
                st.error(f"Value exceeds safe recursion limit ({MAX_SAFE_LIMIT}).")
            else:
                calls = [0]
                res = recursive_factorial(int(n_val), calls)
                st.success(f"**{n_val}! = {res}**")
                st.info(f"Recursive function calls made: **{calls[0]}**")
        else:
            cached_fibonacci.cache_clear()
            res = cached_fibonacci(int(n_val))
            info = cached_fibonacci.cache_info()
            st.success(f"**Fibonacci({n_val}) = {res}**")
            st.info(f"Cache Hits: **{info.hits}** | Cache Misses (Actual Calls): **{info.misses}**")
