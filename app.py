import streamlit as st
import streamlit.components.v1 as components
from groq import Groq

# Page configuration
st.set_page_config(
    page_title="CodeRefine",
    page_icon="🚀",
    layout="wide"
)

# -----------------------------
# Sidebar Section
# -----------------------------

st.sidebar.title("⚙️ CodeRefine Settings")

api_key = st.sidebar.text_input(
    "Enter Groq API Key",
    type="password"
)

st.sidebar.markdown("---")

st.sidebar.markdown("### About CodeRefine")

st.sidebar.write(
    """

st.sidebar.markdown("---")

st.sidebar.write("Built with:")
st.sidebar.write("• Streamlit")
st.sidebar.write("• Groq LLM")
st.sidebar.write("• Generative AI")

# -----------------------------
# HTML UI (index.html integrated)
# -----------------------------

html_ui = """
<!DOCTYPE html>
<html>
<head>

<style>

body{
font-family:Arial;
background:#f4f6f8;
text-align:center;
}

.container{
background:white;
width:85%;
margin:auto;
margin-top:20px;
padding:35px;
border-radius:12px;
box-shadow:0px 0px 15px rgba(0,0,0,0.1);
}

h1{
color:#2e7d32;
}

p{
color:#555;
font-size:16px;
}

</style>

</head>

<body>

<div class="container">

<h1>🚀 CodeRefine</h1>

<p>
Generative AI–Powered Code Review & Optimization Engine
</p>

<p>
Analyze your source code to detect bugs, performance issues,
and best-practice violations using powerful AI models.
</p>

</div>

</body>
</html>
"""

components.html(html_ui, height=250)

# -----------------------------
# Main Application Section
# -----------------------------

st.markdown("## 🧠 AI Code Analyzer")

st.write(
"""

# Language Selection

language = st.selectbox(
    "Select Programming Language",
    [
        "Python",
        "JavaScript",
        "Java",
        "C++",
        "Go",
        "TypeScript"
    ]
)

# Code Input

code = st.text_area(
    "Paste your source code here",
    height=300,
    placeholder="Write or paste your code here..."
)

# -----------------------------
# Analyze Button
# -----------------------------

if st.button("🔍 Analyze Code"):

    if not api_key:
        st.warning("Please enter your Groq API key in the sidebar.")

    elif code.strip() == "":
        st.warning("Please paste some code before analyzing.")

    else:

        client = Groq(api_key=api_key)


        with st.spinner("AI is analyzing the code..."):

            response = client.chat.completions.create(
                model="llama3-8b-8192",
                messages=[
                    {
                        "role": "system",
                        "content": "You are a professional code reviewer."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.2
            )

        result = response.choices[0].message.content

        st.markdown("## 🤖 AI Analysis Result")

        st.write(result)

# -----------------------------
# Extra Information Section
# -----------------------------

st.markdown("---")

st.markdown("## 📊 Why Use CodeRefine?")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("### 🐞 Bug Detection")
    st.write(
        """
Identify logical errors,
syntax problems,
and hidden bugs in your code.
"""
    )

with col2:
    st.markdown("### ⚡ Performance Optimization")
    st.write(
        """
)
with col3:
    st.markdown("### 📈 Code Quality")
    st.write(
        """
)
# -----------------------------
# Footer
# -----------------------------

st.markdown("---")

st.markdown(
"""
<center>


</center>
""",
unsafe_allow_html=True
)