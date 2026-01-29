import streamlit as st
st.answer = input("Обичаш ли Python? ").strip().lower()

if answer == "да":
    print("Супер!")
elif answer == "не":
    print("Ще го харесаш!")
else:
    print("Моля, отговори с 'да' или 'не'.")
