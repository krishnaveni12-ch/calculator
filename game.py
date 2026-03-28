import streamlit as st
import random
st.title("---Guess Me---")
if "number" not in st.session_state:
    st.session_state.number = random.randint(1, 100)
if "attempts" not in st.session_state:
    st.session_state.attempts = 0
max_attempts = 10
guess = st.number_input("Enter your guess (between 1 and 100):", min_value=1, max_value=100, step=1)
if st.button("Submit Guess"):
    st.session_state.attempts += 1
    if guess < st.session_state.number:
        st.warning("GUESS HIGHER! Try again.")
    elif guess > st.session_state.number:
        st.warning("GUESS LOWER! Try again.")
    else:
        st.success(f"Congratulations! You've guessed the number {st.session_state.number} in {st.session_state.attempts} attempts!")
        st.balloons()
        st.snow()
        st.session_state.number = random.randint(1, 100)
        st.session_state.attempts = 0
    if st.session_state.attempts >= max_attempts:
        st.error(f"Game Over! The correct number was {st.session_state.number}. Starting a new game.")
        st.session_state.number = random.randint(1, 100)
        st.session_state.attempts = 0
    st.write(f"Attempts Remaining: {max_attempts - st.session_state.attempts}")
    if st.button("Restart Game"):
        st.session_state.number = random.randint(1, 100)
        st.session_state.attempts = 0
        st.info("Game restarted! Guess the new number.")