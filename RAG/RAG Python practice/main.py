import langchain_helper as lch
import streamlit as st

# front end of site
st.title("Pets name generator")
user_animal_type = st.sidebar.selectbox("What is your pet?", ("Cat","Dog", "Cow", "Hamster"))

if user_animal_type == "Cat":
    pet_color = st.sidebar.text_area("What color is your cat?", max_chars=15)

elif user_animal_type == "Dog":
    pet_color = st.sidebar.text_area("What color is your Dog?", max_chars=15)

elif user_animal_type == "Cow":
    pet_color = st.sidebar.text_area("What color is your cow?", max_chars=15)

elif user_animal_type == "Hamster":
    pet_color = st.sidebar.text_area("What color is your hamster?", max_chars=15)

# now we want out site to print name of animal so we need our "langchain_helper.py" to run 

if pet_color:
    response = lch.generate_pet_name(user_animal_type, pet_color)
    # st.text(response["pet_name"])
    st.text(response)