import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Streamlit Calculator",
                   page_icon="📱", layout="centered")

st.markdown(
    """
    <style>
    .stApp {
        background:
            radial-gradient(circle at 12% 8%, #22354d 0%, transparent 34%),
            radial-gradient(circle at 88% 0%, #244b46 0%, transparent 38%),
            linear-gradient(145deg, #0f1726 0%, #101b2d 55%, #0d1d1a 100%);
    }

    .block-container {
        max-width: 470px;
        margin-top: 1.2rem;
        padding: 1.25rem 1.15rem 1.3rem;
        border-radius: 24px;
        background: rgba(15, 22, 36, 0.82);
        border: 1px solid rgba(255, 255, 255, 0.09);
        box-shadow: 0 24px 55px rgba(0, 0, 0, 0.45);
        backdrop-filter: blur(8px);
    }

    h1 {
        color: #f2f7ff;
        text-align: center;
        letter-spacing: 0.02em;
        margin-bottom: 0.9rem !important;
    }

    .stCaption {
        text-align: center;
        color: #b8c8df;
    }

    .stTextInput > div > div > input {
        text-align: right;
        font-size: 2rem;
        font-weight: 700;
        color: #f6fbff;
        background: #0b1424;
        border: 2px solid #2a3f5f;
        border-radius: 14px;
        padding: 0.65rem 0.9rem;
        box-shadow: inset 0 1px 3px rgba(0, 0, 0, 0.35);
    }

    .stTextInput > div > div > input:focus {
        border-color: #58a6ff;
        box-shadow: 0 0 0 3px rgba(88, 166, 255, 0.22);
    }

    .stButton > button {
        width: 100%;
        height: 3.1rem;
        border-radius: 14px;
        border: 1px solid #2a3954;
        font-size: 1.1rem;
        font-weight: 700;
        color: #e8f1ff;
        background: linear-gradient(180deg, #1a2638 0%, #151f30 100%);
        box-shadow: 0 6px 12px rgba(0, 0, 0, 0.35);
        transition: transform 0.08s ease, box-shadow 0.15s ease, filter 0.15s ease;
    }

    .stButton > button:hover {
        transform: translateY(-1px);
        box-shadow: 0 10px 18px rgba(0, 0, 0, 0.4);
        filter: brightness(1.08);
    }

    .stButton > button:active {
        transform: translateY(0);
    }

    @media (max-width: 600px) {
        .block-container {
            margin-top: 0.6rem;
            border-radius: 18px;
            padding: 1rem;
        }

        .stTextInput > div > div > input {
            font-size: 1.7rem;
        }

        .stButton > button {
            height: 2.9rem;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)
st.title("Hi! Shahzaib Hussain 🧮Calculator🧮")
# st.title("Calculator")


if "math_equation" not in st.session_state:
    st.session_state.math_equation = ""


def validate_input() -> None:
    allowed_chars = "0123456789+-*/."
    current_value = st.session_state.math_equation
    st.session_state.math_equation = "".join(
        ch for ch in current_value if ch in allowed_chars)


def add_to_calc(value: str) -> None:
    if st.session_state.math_equation == "Error":
        st.session_state.math_equation = ""
    st.session_state.math_equation += str(value)


def backspace_calc() -> None:
    if st.session_state.math_equation == "Error":
        st.session_state.math_equation = ""
    else:
        st.session_state.math_equation = st.session_state.math_equation[:-1]


def calculate_result() -> None:
    try:
        result = eval(st.session_state.math_equation)
        st.session_state.math_equation = str(result)
    except Exception:
        st.session_state.math_equation = "Error"


def clear_calc() -> None:
    st.session_state.math_equation = ""


def submit_from_input() -> None:
    validate_input()
    calculate_result()


st.text_input(
    label="Calculator Display",
    label_visibility="collapsed",
    key="math_equation",
    on_change=submit_from_input,
    placeholder="0",
)

st.markdown("<div style='height:0.2rem'></div>", unsafe_allow_html=True)

rows = [
    ["C", "⌫", "/", "×"],
    ["7", "8", "9", "−"],
    ["4", "5", "6", "＋"],
    ["1", "2", "3", "="],
]

for r_index, row in enumerate(rows):
    cols = st.columns(4, gap="small")
    for c_index, btn in enumerate(row):
        with cols[c_index]:
            if btn == "C":
                st.button(btn, on_click=clear_calc, use_container_width=True,
                          key=f"btn_{r_index}_{c_index}_{btn}")
            elif btn == "⌫":
                st.button(btn, on_click=backspace_calc, use_container_width=True,
                          key=f"btn_{r_index}_{c_index}_{btn}")
            elif btn == "=":
                st.button(btn, on_click=calculate_result,
                          use_container_width=True, key=f"btn_{r_index}_{c_index}_{btn}")
            else:
                value = btn
                if btn == "×":
                    value = "*"
                elif btn == "−":
                    value = "-"
                elif btn == "÷":
                    value = "/"
                elif btn == "＋":
                    value = "+"
                st.button(
                    btn,
                    on_click=add_to_calc,
                    args=(value,),
                    use_container_width=True,
                    key=f"btn_{r_index}_{c_index}_{btn}",
                )

col_a, col_b = st.columns([3, 1], gap="small")
with col_a:
    st.button("0", on_click=add_to_calc, args=("0",),
              use_container_width=True, key="btn_zero")
with col_b:
    st.button(".", on_click=add_to_calc, args=(".",),
              use_container_width=True, key="btn_dot")

components.html(
    """
    <script>
    const doc = window.parent.document;

    function clickByText(text) {
      const buttons = doc.querySelectorAll('button');
      for (const button of buttons) {
        if (button.innerText.trim() === text) {
          button.click();
          return true;
        }
      }
      return false;
    }

    function isTypingTarget(target) {
      if (!target) return false;
      const tag = target.tagName;
      return tag === 'INPUT' || tag === 'TEXTAREA' || target.isContentEditable;
    }

    if (!window.__calculator_keyboard_listener__) {
      doc.addEventListener('keydown', function(event) {
        const key = event.key;
        const typing = isTypingTarget(event.target);

        if (key === 'Enter') {
          if (typing) {
            return;
          }
          event.preventDefault();
          clickByText('=');
          return;
        }

        if (key === 'Escape') {
          event.preventDefault();
          clickByText('C');
          return;
        }

        if (key === 'Backspace' && !typing) {
          event.preventDefault();
          clickByText('⌫');
          return;
        }

        if (typing) return;

        const allowed = '0123456789+-*/.';
        if (allowed.includes(key)) {
          event.preventDefault();
          if (key === '*') {
            clickByText('×');
            return;
          }
          if (key === '-') {
            clickByText('−');
            return;
          }
          if (key === '/') {
            clickByText('÷');
            return;
          }
          if (key === '+') {
            clickByText('＋');
            return;
          }
          clickByText(key);
        }
      });

      window.__calculator_keyboard_listener__ = true;
    }
    </script>
    """,
    height=0,
)
