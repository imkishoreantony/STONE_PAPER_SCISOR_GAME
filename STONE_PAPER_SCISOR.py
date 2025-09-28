import streamlit as st
import random

st.title("✊✋✌ Rock Paper Scissors")

choices = ["Rock", "Paper", "Scissors"]
user_choice = st.radio("Choose one:", choices)
computer_choice = random.choice(choices)

if st.button("Play"):
    st.write(f"🤖 Computer chose: **{computer_choice}**")

    if user_choice == computer_choice:
        st.info("It's a draw!")
    elif (user_choice == "Rock" and computer_choice == "Scissors") or \
         (user_choice == "Scissors" and computer_choice == "Paper") or \
         (user_choice == "Paper" and computer_choice == "Rock"):
        st.success("🎉 You win!")
    else:
        st.error("😢 You lose!")
