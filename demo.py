import streamlit as st 
import pandas as pd 
import numpy as np    
# st.title("helllo , streamlit")
# st.write(".streamlit: this is your first task")
# st.text("lets get started")


# name=st.text_input("enter your name:")
# if st.button("greet"):
#     st.success(f"hello,{name}")

# df=pd.DataFrame(np.random.randn(10,2),columns=['A','B'])
# st.line_chart(df)
# st.bar_chart(df)

# st.sidebar.title("navigation")
# st.image("https://www.pexels.com/photo/close-up-photograph-of-flowers-931177/",caption="simple image")   
# st.video("https://www.youtube.com/watch?v=eWRfhZUzrAc") 

# upload_file=st.file_uploader("upload a csv", type='csv')
# if upload_file:
#     df=pd.read_csv(upload_file)
#     st.dataframe(df)

# st.title("text and markdown demo")
# st.header("this is the header")
# st.subheader("this is a subheader")
# st.markdown("**Bold**,**Italic**,'Code',[link](https://streamlit.io)")
# st.code("for i in range(5):print(i)",language="python")
# st.text_input("what is your name?")
# st.text_area("write something...")
# st.number_input("pick a number", min_value=8,max_value=100)
# st.slider("choose a range",0,100)
# st.selectbox("select a fruit",["apple","banana","mango"])
# st.multiselect("chooose toppings",["cheese","Tomato","Olives"])
# st.radio("pick one",["option A","option B"])
# st.checkbox("I agree to the teers")

# if st.button("click me"):
#     st.success("button clicked")
    
# if st.checkbox("show details"):
#     st.info("here are more details")
    
# option=st.radio("choose view",["show chart","show table"])
# if option=="show chart":
#     st.write("chart would appear here")
# else:
#     st.write("table would appear here")

with st.form("login form"):
    username=st.text_input("Username")
    password=st.text_input("password",type="password")
    submitted=st.form_submit_button("login")
    
if submitted:
    st.success(f"welcome,{username}")
    