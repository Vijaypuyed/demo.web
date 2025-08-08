import streamlit as st


#   st.title("Welcome to my world")
#   st.write("This is a simple Streamlit app.") 

#   st.header("Python Web App")
#   st.markdown("I love python")

#   st.code( """for i in range(5,1,1) :
#           print("hello")
#       """)

#   st.header("Dataser in CSC Nanded")
#   dataset = pd.read_csv("2020010484.csv")

#   st.dataframe(dataset)

st.header("Vijay Sanjay Puyed")
name = st.text_input("Enter Your Name")
st.write("your name is", name)
adr = st.text_area("Enter Your Address")
classData = st.selectbox("Select Your Class", ["1st", "2nd", "3rd", "4th", "5th"])
st.write("Your class is", classData)

button = st.button("Submit")

if button:
    st.markdown(f"""
    NameL {name}
""")