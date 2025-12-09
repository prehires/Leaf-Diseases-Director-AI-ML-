import streamlit as st
import requests
from datetime import datetime

# Set Streamlit theme to wide mode with custom config
st.set_page_config(
    page_title="🌿 Leaf Disease Detection System",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Enhanced modern CSS with animations and better aesthetics
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap');
    
    * {
        font-family: 'Inter', sans-serif;
    }
    
    .stApp {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        background-attachment: fixed;
    }
    
    .main-container {
        background: rgba(255, 255, 255, 0.95);
        border-radius: 20px;
        padding: 2rem;
        margin: 1rem;
        box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
    }
    
    .header-container {
        text-align: center;
        padding: 2rem 0;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 15px;
        margin-bottom: 2rem;
        box-shadow: 0 10px 30px rgba(102, 126, 234, 0.3);
    }
    
    .header-title {
        color: white;
        font-size: 3em;
        font-weight: 700;
        margin: 0;
        text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.2);
        animation: fadeInDown 0.8s ease-out;
    }
    
    .header-subtitle {
        color: rgba(255, 255, 255, 0.95);
        font-size: 1.3em;
        margin-top: 0.5rem;
        font-weight: 300;
        animation: fadeInUp 0.8s ease-out;
    }
    
    @keyframes fadeInDown {
        from {
            opacity: 0;
            transform: translateY(-20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes fadeInUp {
        from {
            opacity: 0;
            transform: translateY(20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    .result-card {
        background: linear-gradient(135deg, #ffffff 0%, #f8f9fa 100%);
        border-radius: 20px;
        box-shadow: 0 10px 40px rgba(0, 0, 0, 0.1);
        padding: 2.5em;
        margin-top: 2em;
        margin-bottom: 2em;
        border: 1px solid rgba(102, 126, 234, 0.1);
        transition: all 0.3s ease;
        animation: slideIn 0.5s ease-out;
    }
    
    @keyframes slideIn {
        from {
            opacity: 0;
            transform: translateY(30px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    .result-card:hover {
        box-shadow: 0 15px 50px rgba(102, 126, 234, 0.2);
        transform: translateY(-5px);
    }
    
    .disease-title {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        font-size: 2.5em;
        font-weight: 700;
        margin-bottom: 0.5em;
        letter-spacing: -0.5px;
    }
    
    .section-title {
        color: #667eea;
        font-size: 1.4em;
        margin-top: 1.5em;
        margin-bottom: 0.8em;
        font-weight: 600;
        border-left: 4px solid #667eea;
        padding-left: 15px;
    }
    
    .info-badge {
        display: inline-block;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 25px;
        padding: 0.5em 1.2em;
        font-size: 1em;
        margin-right: 0.8em;
        margin-bottom: 0.5em;
        font-weight: 500;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
        transition: all 0.3s ease;
    }
    
    .info-badge:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(102, 126, 234, 0.4);
    }
    
    .symptom-list, .cause-list, .treatment-list {
        margin-left: 1.5em;
        margin-bottom: 1em;
        line-height: 1.8;
    }
    
    .symptom-list li, .cause-list li, .treatment-list li {
        margin-bottom: 0.5em;
        color: #2d3748;
        font-size: 1.05em;
    }
    
    .timestamp {
        color: #718096;
        font-size: 0.95em;
        margin-top: 2em;
        text-align: right;
        font-style: italic;
    }
    
    .upload-section {
        background: white;
        border-radius: 15px;
        padding: 2rem;
        box-shadow: 0 5px 20px rgba(0, 0, 0, 0.08);
        margin-bottom: 1rem;
    }
    
    .stButton>button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 30px;
        padding: 0.8rem 2.5rem;
        font-size: 1.1em;
        font-weight: 600;
        box-shadow: 0 8px 25px rgba(102, 126, 234, 0.4);
        transition: all 0.3s ease;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    .stButton>button:hover {
        transform: translateY(-3px);
        box-shadow: 0 12px 35px rgba(102, 126, 234, 0.5);
    }
    
    .sidebar .sidebar-content {
        background: linear-gradient(180deg, #667eea 0%, #764ba2 100%);
    }
    
    .tip-box {
        background: linear-gradient(135deg, #ffeaa7 0%, #fdcb6e 100%);
        border-radius: 12px;
        padding: 1rem;
        margin: 1rem 0;
        border-left: 4px solid #fdcb6e;
        box-shadow: 0 4px 15px rgba(253, 203, 110, 0.3);
    }
    
    .stat-box {
        background: white;
        border-radius: 12px;
        padding: 1.5rem;
        margin: 1rem 0;
        text-align: center;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
    }
    
    .stat-number {
        font-size: 2.5em;
        font-weight: 700;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    
    .stat-label {
        color: #718096;
        font-size: 0.9em;
        margin-top: 0.5rem;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    </style>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.markdown("### 🌿 About This Project")
    st.markdown("""
    This AI-powered system detects plant diseases from leaf images using advanced computer vision and natural language processing.
    """)
    
    st.markdown("---")
    
    st.markdown("### 📊 Quick Stats")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        <div class="stat-box">
            <div class="stat-number">500+</div>
            <div class="stat-label">Diseases</div>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div class="stat-box">
            <div class="stat-number">95%</div>
            <div class="stat-label">Accuracy</div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.markdown("### 💡 Tips for Best Results")
    st.markdown("""
    <div class="tip-box">
    <strong>📸 Image Quality:</strong><br>
    • Use clear, well-lit photos<br>
    • Focus on the affected area<br>
    • Avoid blurry images<br>
    • Include the entire leaf if possible
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.markdown("### 🔬 Supported Disease Types")
    st.markdown("""
    - 🍄 Fungal Diseases
    - 🦠 Bacterial Infections
    - 🧬 Viral Diseases
    - 🐛 Pest Damage
    - 🌱 Nutrient Deficiencies
    - ☀️ Environmental Stress
    """)
    
    st.markdown("---")
    
    st.markdown("### ℹ️ How It Works")
    st.markdown("""
    1. **Upload** a leaf image
    2. **AI Analysis** using advanced vision models
    3. **Get Results** with treatment recommendations
    """)

# Main content
st.markdown("""
    <div class="header-container">
        <h1 class="header-title">🌿 Leaf Disease Detection System</h1>
        <p class="header-subtitle">AI-Powered Plant Health Analysis & Treatment Recommendations</p>
    </div>
""", unsafe_allow_html=True)

# API URL
api_url = "http://leaf-diseases-detect.vercel.app"

# Create two columns for layout
col1, col2 = st.columns([1, 1.5])

with col1:
    st.markdown('<div class="upload-section">', unsafe_allow_html=True)
    st.markdown("### 📤 Upload Leaf Image")
    uploaded_file = st.file_uploader(
        "Choose an image file", 
        type=["jpg", "jpeg", "png"],
        help="Upload a clear image of a plant leaf for disease detection"
    )
    
    if uploaded_file is not None:
        st.markdown("#### 🖼️ Image Preview")
        st.image(uploaded_file, caption="Uploaded Image", use_container_width=True)
        
        file_details = {
            "Filename": uploaded_file.name,
            "FileType": uploaded_file.type,
            "FileSize": f"{uploaded_file.size / 1024:.2f} KB"
        }
        st.json(file_details)
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    if uploaded_file is not None:
        st.markdown('<div class="upload-section">', unsafe_allow_html=True)
        st.markdown("### 🔍 Analysis")
        
        if st.button("🚀 Detect Disease", use_container_width=True):
            with st.spinner("🔬 Analyzing image with AI... Please wait..."):
                try:
                    files = {
                        "file": (uploaded_file.name, uploaded_file.getvalue(), uploaded_file.type)
                    }
                    response = requests.post(
                        f"{api_url}/disease-detection-file", 
                        files=files,
                        timeout=30
                    )
                    
                    if response.status_code == 200:
                        result = response.json()
                        
                        if result.get("disease_type") == "invalid_image":
                            st.markdown("<div class='result-card'>", unsafe_allow_html=True)
                            st.markdown(
                                "<div class='disease-title'>⚠️ Invalid Image</div>", 
                                unsafe_allow_html=True
                            )
                            st.markdown(
                                "<div style='color: #e74c3c; font-size: 1.2em; margin-bottom: 1em;'>Please upload a clear image of a plant leaf for accurate disease detection.</div>", 
                                unsafe_allow_html=True
                            )
                            
                            if result.get("symptoms"):
                                st.markdown(
                                    "<div class='section-title'>❌ Issue</div>", 
                                    unsafe_allow_html=True
                                )
                                st.markdown("<ul class='symptom-list'>", unsafe_allow_html=True)
                                for symptom in result.get("symptoms", []):
                                    st.markdown(f"<li>{symptom}</li>", unsafe_allow_html=True)
                                st.markdown("</ul>", unsafe_allow_html=True)
                            
                            if result.get("treatment"):
                                st.markdown(
                                    "<div class='section-title'>💡 What to Do</div>", 
                                    unsafe_allow_html=True
                                )
                                st.markdown("<ul class='treatment-list'>", unsafe_allow_html=True)
                                for treat in result.get("treatment", []):
                                    st.markdown(f"<li>{treat}</li>", unsafe_allow_html=True)
                                st.markdown("</ul>", unsafe_allow_html=True)
                            
                            st.markdown("</div>", unsafe_allow_html=True)
                        
                        elif result.get("disease_detected"):
                            st.markdown("<div class='result-card'>", unsafe_allow_html=True)
                            st.markdown(
                                f"<div class='disease-title'>🦠 {result.get('disease_name', 'Unknown Disease')}</div>", 
                                unsafe_allow_html=True
                            )
                            
                            st.markdown(
                                f"<span class='info-badge'>📋 Type: {result.get('disease_type', 'N/A').title()}</span>", 
                                unsafe_allow_html=True
                            )
                            st.markdown(
                                f"<span class='info-badge'>⚠️ Severity: {result.get('severity', 'N/A').title()}</span>", 
                                unsafe_allow_html=True
                            )
                            st.markdown(
                                f"<span class='info-badge'>🎯 Confidence: {result.get('confidence', 'N/A')}%</span>", 
                                unsafe_allow_html=True
                            )
                            
                            if result.get("symptoms"):
                                st.markdown(
                                    "<div class='section-title'>🔍 Symptoms Detected</div>", 
                                    unsafe_allow_html=True
                                )
                                st.markdown("<ul class='symptom-list'>", unsafe_allow_html=True)
                                for symptom in result.get("symptoms", []):
                                    st.markdown(f"<li>{symptom}</li>", unsafe_allow_html=True)
                                st.markdown("</ul>", unsafe_allow_html=True)
                            
                            if result.get("possible_causes"):
                                st.markdown(
                                    "<div class='section-title'>🌡️ Possible Causes</div>", 
                                    unsafe_allow_html=True
                                )
                                st.markdown("<ul class='cause-list'>", unsafe_allow_html=True)
                                for cause in result.get("possible_causes", []):
                                    st.markdown(f"<li>{cause}</li>", unsafe_allow_html=True)
                                st.markdown("</ul>", unsafe_allow_html=True)
                            
                            if result.get("treatment"):
                                st.markdown(
                                    "<div class='section-title'>💊 Treatment Recommendations</div>", 
                                    unsafe_allow_html=True
                                )
                                st.markdown("<ul class='treatment-list'>", unsafe_allow_html=True)
                                for treat in result.get("treatment", []):
                                    st.markdown(f"<li>{treat}</li>", unsafe_allow_html=True)
                                st.markdown("</ul>", unsafe_allow_html=True)
                            
                            st.markdown(
                                f"<div class='timestamp'>🕒 Analysis completed at: {result.get('analysis_timestamp', 'N/A')}</div>", 
                                unsafe_allow_html=True
                            )
                            st.markdown("</div>", unsafe_allow_html=True)
                        
                        else:
                            st.markdown("<div class='result-card'>", unsafe_allow_html=True)
                            st.markdown(
                                "<div class='disease-title'>✅ Healthy Leaf Detected</div>", 
                                unsafe_allow_html=True
                            )
                            st.markdown(
                                "<div style='color: #27ae60; font-size: 1.2em; margin-bottom: 1em;'>Great news! No disease detected in this leaf. The plant appears to be healthy! 🌱</div>", 
                                unsafe_allow_html=True
                            )
                            st.markdown(
                                f"<span class='info-badge'>✓ Status: {result.get('disease_type', 'Healthy').title()}</span>", 
                                unsafe_allow_html=True
                            )
                            st.markdown(
                                f"<span class='info-badge'>🎯 Confidence: {result.get('confidence', 'N/A')}%</span>", 
                                unsafe_allow_html=True
                            )
                            st.markdown(
                                f"<div class='timestamp'>🕒 Analysis completed at: {result.get('analysis_timestamp', 'N/A')}</div>", 
                                unsafe_allow_html=True
                            )
                            st.markdown("</div>", unsafe_allow_html=True)
                    
                    else:
                        st.error(f"❌ API Error: {response.status_code}")
                        st.write(response.text)
                
                except requests.exceptions.Timeout:
                    st.error("⏱️ Request timed out. Please try again.")
                except requests.exceptions.ConnectionError:
                    st.error("🔌 Connection error. Please check your internet connection.")
                except Exception as e:
                    st.error(f"❌ Error: {str(e)}")
        
        st.markdown('</div>', unsafe_allow_html=True)
    else:
        st.info("👈 Please upload a leaf image to begin analysis")

# Footer
st.markdown("---")
st.markdown("""
    <div style='text-align: center; color: white; padding: 2rem;'>
        <h3 style='color: white;'>🌿 Leaf Disease Detection System</h3>
        <p style='color: rgba(255, 255, 255, 0.8);'>Powered by AI • Built with Streamlit & FastAPI</p>
        <p style='color: rgba(255, 255, 255, 0.7); font-size: 0.9em;'>
            Helping farmers and gardeners protect their plants with cutting-edge technology
        </p>
    </div>
""", unsafe_allow_html=True)
