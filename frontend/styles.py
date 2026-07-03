def load_css():
    return """
<style>

/* Hide Streamlit Main Menu */
#MainMenu {
    visibility: hidden;
}

/* Hide Footer */
footer {
    visibility: hidden;
}

/* ---------------------------
   DO NOT HIDE HEADER
   The header contains the sidebar
   toggle button (☰ / >), Deploy,
   and Settings.
---------------------------- */

/*
header {
    visibility: hidden;
}
*/

/* Main Background */

.stApp {
    background: #0f172a;
}

/* Sidebar */

[data-testid="stSidebar"] {
    background: #111827;
}

/* Sidebar Text */

[data-testid="stSidebar"] * {
    color: white;
}

/* Titles */

h1, h2, h3 {
    color: white;
}

/* Metric Cards */

div[data-testid="stMetric"] {
    background: #1e293b;
    padding: 20px;
    border-radius: 18px;
    border: 1px solid #334155;
}

/* Buttons */

.stButton > button {
    background: #4f46e5;
    color: white;
    border: none;
    border-radius: 12px;
    height: 50px;
    font-weight: bold;
    width: 100%;
}

.stButton > button:hover {
    background: #6366f1;
}

/* DataFrame */

[data-testid="stDataFrame"] {
    border-radius: 15px;
}

</style>
"""