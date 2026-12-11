import streamlit as st

st.set_page_config(
    page_title="Greeting App"
)

st.title("Greeting App")
st.markdown("Enter your name below")

name = st.text_input(
    "What's your name?",
    placeholder="type here...",
    max_chars=50
)

if st.button("Hi", use_container_width=True):
    if name.strip():
        st.success(f"Hi {name.strip()}!")
    else:
        st.warning("Enter your name first")

st.caption("Made by Arjun U (very basic and minimal I know haha)")