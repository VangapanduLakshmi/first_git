import streamlit as st
st.title("check whether the number is even or odd")

num = st.number_input("enter your number")
if st.button("click me for the output"):
    if num %2 == 0:
        st.write("even number")
    else:
        st.write("odd number")


