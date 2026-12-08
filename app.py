
# ============================================
# AI MATH LEARNING ASSISTANT
# Addition and Subtraction Learning Website
# ============================================

# Import required libraries
import streamlit as st
import random
from gtts import gTTS
from io import BytesIO

# ============================================
# 1. PAGE CONFIGURATION
# ============================================

# Configure the website page
st.set_page_config(
    page_title="AI Math Learning Assistant",
    page_icon="🧮",
    layout="centered"
)

# ============================================
# 2. WEBSITE TITLE
# ============================================

st.title("🧮 AI Math Learning Assistant")

st.write(
    "Welcome! Let's learn Addition and Subtraction "
    "with your friendly AI Math Teacher."
)

st.divider()

# ============================================
# 3. SESSION STATE INITIALIZATION
# ============================================

# Session state stores student progress between reruns

if "score" not in st.session_state:
    st.session_state.score = 0

if "total" not in st.session_state:
    st.session_state.total = 0

if "question" not in st.session_state:
    st.session_state.question = None

if "feedback" not in st.session_state:
    st.session_state.feedback = ""

if "voice_bytes" not in st.session_state:
    st.session_state.voice_bytes = None

if "question_id" not in st.session_state:
    st.session_state.question_id = 0

if "answered_correctly" not in st.session_state:
    st.session_state.answered_correctly = False

# ============================================
# 4. TEXT TO SPEECH FUNCTION
# ============================================

def generate_voice(text):
    """
    Convert feedback text into spoken audio.
    gTTS generates an MP3 voice file.
    """

    try:
        # Create a temporary audio file in memory
        audio_buffer = BytesIO()

        # Generate English voice
        tts = gTTS(
            text=text,
            lang="en",
            slow=False
        )

        # Save audio into memory
        tts.write_to_fp(audio_buffer)

        # Return audio bytes
        audio_buffer.seek(0)

        return audio_buffer.getvalue()

    except Exception as e:
        # Return None if internet or TTS service fails
        st.warning(f"Voice generation unavailable: {e}")
        return None


# ============================================
# 5. QUESTION GENERATION FUNCTION
# ============================================

def generate_question(operation, difficulty):
    """
    Generate random addition or subtraction questions.
    Difficulty determines the number range.
    """

    # Set the maximum number based on difficulty
    if difficulty == "Easy":
        maximum = 10

    elif difficulty == "Medium":
        maximum = 50

    else:
        maximum = 100

    # Generate two random numbers
    num1 = random.randint(1, maximum)
    num2 = random.randint(1, maximum)

    # Addition question
    if operation == "Addition":
        symbol = "+"
        answer = num1 + num2

    # Subtraction question
    else:
        # Make sure the answer is not negative
        if num2 > num1:
            num1, num2 = num2, num1

        symbol = "-"
        answer = num1 - num2

    # Return question details
    return {
        "num1": num1,
        "num2": num2,
        "symbol": symbol,
        "operation": operation,
        "answer": answer
    }


# ============================================
# 6. SIDEBAR SETTINGS
# ============================================

st.sidebar.header("⚙️ Learning Settings")

# Student name
student_name = st.sidebar.text_input(
    "Enter Student Name",
    placeholder="Enter your name"
)

# Select mathematical operation
operation = st.sidebar.selectbox(
    "Select Operation",
    ["Addition", "Subtraction"]
)

# Select difficulty
difficulty = st.sidebar.selectbox(
    "Select Difficulty",
    ["Easy", "Medium", "Hard"]
)

# Enable or disable voice feedback
voice_enabled = st.sidebar.checkbox(
    "Enable Teacher Voice",
    value=True
)

st.sidebar.info(
    "Your AI teacher will speak when you submit an answer."
)

# ============================================
# 7. START LEARNING
# ============================================

if st.sidebar.button("🚀 Start Learning", use_container_width=True):

    # Reset student progress
    st.session_state.score = 0
    st.session_state.total = 0

    # Generate first question
    st.session_state.question = generate_question(
        operation,
        difficulty
    )

    # Reset question information
    st.session_state.question_id += 1
    st.session_state.feedback = ""
    st.session_state.voice_bytes = None
    st.session_state.answered_correctly = False

# ============================================
# 8. DISPLAY STUDENT INFORMATION
# ============================================

if student_name:
    st.subheader(f"Hello, {student_name}! 👋")

# Display score
col1, col2 = st.columns(2)

with col1:
    st.metric(
        "⭐ Your Score",
        st.session_state.score
    )

with col2:
    st.metric(
        "📝 Questions Attempted",
        st.session_state.total
    )

st.divider()

# ============================================
# 9. DISPLAY MATHEMATICS QUESTION
# ============================================

if st.session_state.question is None:

    st.info(
        "Select Addition or Subtraction and click "
        "'Start Learning' to begin!"
    )

else:

    # Get current question
    q = st.session_state.question

    st.subheader("📚 Solve This Question")

    st.markdown(
        f"<h1 style='text-align:center;'>"
        f"{q['num1']} {q['symbol']} {q['num2']} = ?"
        f"</h1>",
        unsafe_allow_html=True
    )

    # ========================================
    # 10. STUDENT ANSWER INPUT
    # ========================================

    # Use a form to submit the answer
    with st.form(
        key=f"answer_form_{st.session_state.question_id}"
    ):

        student_answer = st.number_input(
            "Enter Your Answer",
            min_value=0,
            step=1,
            value=0,
            key=f"answer_{st.session_state.question_id}"
        )

        submit = st.form_submit_button(
            "✅ Check My Answer",
            use_container_width=True
        )

    # ========================================
    # 11. ANSWER VALIDATION
    # ========================================

    if submit and not st.session_state.answered_correctly:

        # Increase attempted question count only once
        st.session_state.total += 1

        # Check whether the answer is correct
        if int(student_answer) == q["answer"]:

            # Increase score
            st.session_state.score += 1

            # Store feedback
            feedback_text = (
                f"Excellent! Correct answer! "
                f"{q['num1']} {q['operation']} "
                f"{q['num2']} equals {q['answer']}. "
                f"Great job! Keep learning!"
            )

            st.session_state.feedback = feedback_text

            # Mark question as completed
            st.session_state.answered_correctly = True

        else:

            # Wrong answer feedback
            feedback_text = (
                f"Not quite right! Please try again. "
                f"What is {q['num1']} {q['operation']} "
                f"{q['num2']}? Take your time!"
            )

            st.session_state.feedback = feedback_text

        # Generate voice feedback
        if voice_enabled:
            st.session_state.voice_bytes = generate_voice(
                feedback_text
            )
        else:
            st.session_state.voice_bytes = None

    # ========================================
    # 12. DISPLAY FEEDBACK
    # ========================================

    if st.session_state.feedback:

        if st.session_state.answered_correctly:

            st.success(st.session_state.feedback)

        else:

            st.warning(st.session_state.feedback)

        # Play the generated teacher voice
        if st.session_state.voice_bytes:

            st.audio(
                st.session_state.voice_bytes,
                format="audio/mp3",
                autoplay=True
            )

    # ========================================
    # 13. NEXT QUESTION
    # ========================================

    if st.session_state.answered_correctly:

        if st.button(
            "➡️ Next Question",
            use_container_width=True
        ):

            # Generate another question
            st.session_state.question = generate_question(
                operation,
                difficulty
            )

            # Update question ID
            st.session_state.question_id += 1

            # Clear previous feedback
            st.session_state.feedback = ""
            st.session_state.voice_bytes = None
            st.session_state.answered_correctly = False

            # Refresh the website
            st.rerun()

# ============================================
# 14. FOOTER
# ============================================

st.divider()

st.caption(
    "🧮 AI Math Learning Assistant | "
    "Learn Mathematics Step by Step!"
)
