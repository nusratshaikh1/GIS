import streamlit as st

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="Food Management Blog", layout="wide")

# ---------------- CUSTOM CSS ----------------
st.markdown("""
    <style>
    .main {
        background-color: #eef2f7;
    }

    .title {
        font-size: 42px;
        font-weight: bold;
        color: #1f2937;
        text-align: center;
        margin-bottom: 10px;
    }

    .subtitle {
        text-align: center;
        color: #6b7280;
        margin-bottom: 30px;
    }

    .card {
        background-color: white;
        padding: 20px;
        border-radius: 12px;
        box-shadow: 0 4px 10px rgba(0,0,0,0.08);
        margin-bottom: 20px;
    }

    .sidebar .sidebar-content {
        background-color: #1f2937;
    }

    .stButton>button {
        background-color: #2563eb;
        color: white;
        border-radius: 8px;
        padding: 8px 16px;
        border: none;
    }

    .stButton>button:hover {
        background-color: #1e40af;
    }
    </style>
""", unsafe_allow_html=True)

# ---------------- TITLE ----------------
st.markdown('<div class="title">Food Management Blog</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Sustainable food practices and efficient management</div>', unsafe_allow_html=True)

# ---------------- MENU ----------------
menu = st.sidebar.selectbox(
    "Navigation",
    ["Home", "View Blogs", "Add Blog"]
)

# ---------------- DATA ----------------
if "blogs" not in st.session_state:
    st.session_state.blogs = [
        {
            "title": "Reducing Food Waste",
            "content": "Plan meals in advance, store food correctly, and avoid unnecessary purchases."
        },
        {
            "title": "Healthy Eating Practices",
            "content": "Maintain a balanced diet by including fruits, vegetables, and essential nutrients."
        }
    ]

# ---------------- HOME ----------------
if menu == "Home":
    st.markdown("""
    <div class="card">
        <h3>About This Blog</h3>
        <p>This platform focuses on food management techniques such as waste reduction, healthy eating, and sustainable practices.</p>
        <ul>
            <li>Meal planning strategies</li>
            <li>Food storage techniques</li>
            <li>Nutritional awareness</li>
            <li>Sustainability in food usage</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

# ---------------- VIEW BLOGS ----------------
if menu == "View Blogs":
    st.header("Blog Posts")

    for blog in st.session_state.blogs:
        st.markdown(f"""
        <div class="card">
            <h3>{blog['title']}</h3>
            <p>{blog['content']}</p>
        </div>
        """, unsafe_allow_html=True)

# ---------------- ADD BLOG ----------------
if menu == "Add Blog":
    st.header("Create New Blog")

    title = st.text_input("Blog Title")
    content = st.text_area("Blog Content", height=150)

    if st.button("Publish"):
        if title and content:
            st.session_state.blogs.append({
                "title": title,
                "content": content
            })
            st.success("Blog published successfully")
        else:
            st.warning("Please fill all fields")