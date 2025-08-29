# app.py

import streamlit as st
from streamlit import session_state
import time
import base64
import os
from vectors import EmbeddingsManager
from chatbot import ChatbotManager

# Custom CSS for better UI
def load_css():
    st.markdown("""
    <style>
    /* Main app styling */
    .main-header {
        background: linear-gradient(13# Contact Page (Enhanced)
eli    st.markdown('<div class="main-header"><h1>📧 Contact & Support</h1><p>Get in touch with Anirban Halder</p></div>', unsafe_allow_html=True) choice == "📧 Contact":
    st.markdown('<div class="main-header"><h1>📧 Contact & Support</h1><p>Get in touch with Anirban Halder</p></div>', unsafe_allow_html=True)g, #1e3c72 0%, #2a5298 100%);
        padding: 2rem;
        border-radius: 10px;
        margin-bottom: 2rem;
        color: white;
        text-align: center;
        box-shadow: 0 4px 15px rgba(30, 60, 114, 0.3);
    }
    
    /* File info styling */
    .file-info {
        background: linear-gradient(135deg, #3a5998 0%, #1e3c72 100%);
        color: white;
        padding: 1rem;
        border-radius: 10px;
        margin: 0.5rem 0;
        box-shadow: 0 2px 8px rgba(30, 60, 114, 0.2);
    }
    
    /* Custom buttons */
    .stButton > button {
        background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 0.6rem 2rem;
        font-weight: 600;
        transition: all 0.3s ease;
        box-shadow: 0 2px 8px rgba(30, 60, 114, 0.3);
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 15px rgba(30, 60, 114, 0.4);
        background: linear-gradient(135deg, #2a5298 0%, #1e3c72 100%);
    }
    
    /* Progress bars */
    .stProgress > div > div > div > div {
        background: linear-gradient(90deg, #1e3c72 0%, #2a5298 100%);
    }
    
    /* Feature cards */
    .feature-card {
        padding: 1.5rem;
        border-radius: 10px;
        text-align: center;
        color: white;
        margin: 0.5rem 0;
        box-shadow: 0 3px 10px rgba(0,0,0,0.1);
    }
    
    .feature-card-1 {
        background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
    }
    
    .feature-card-2 {
        background: linear-gradient(135deg, #34495e 0%, #2c3e50 100%);
    }
    
    .feature-card-3 {
        background: linear-gradient(135deg, #3a5998 0%, #1e3c72 100%);
    }
    
    .feature-card-4 {
        background: linear-gradient(135deg, #2980b9 0%, #34495e 100%);
    }
    
    /* Contact cards */
    .contact-card {
        padding: 2rem;
        border-radius: 10px;
        color: white;
        margin: 1rem 0;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
    }
    
    .contact-card-1 {
        background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
    }
    
    .contact-card-2 {
        background: linear-gradient(135deg, #34495e 0%, #2c3e50 100%);
    }
    
    /* Hide default Streamlit elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Custom scrollbar for chat messages */
    div[style*="height: 400px"]::-webkit-scrollbar {
        width: 8px;
    }
    
    div[style*="height: 400px"]::-webkit-scrollbar-track {
        background: rgba(30, 60, 114, 0.1);
        border-radius: 10px;
    }
    
    div[style*="height: 400px"]::-webkit-scrollbar-thumb {
        background: linear-gradient(45deg, #1e3c72 0%, #2a5298 100%);
        border-radius: 10px;
    }
    
    div[style*="height: 400px"]::-webkit-scrollbar-thumb:hover {
        background: linear-gradient(45deg, #2a5298 0%, #1e3c72 100%);
    }
    
    /* Ensure chat input has proper styling */
    .stChatInput > div > div > input {
        background: rgba(30, 60, 114, 0.05);
        border: 2px solid rgba(30, 60, 114, 0.2);
        border-radius: 25px;
        padding: 0.75rem 1.5rem;
        color: #1e3c72;
        font-size: 1rem;
    }
    
    .stChatInput > div > div > input:focus {
        border-color: #2a5298;
        box-shadow: 0 0 0 3px rgba(42, 82, 152, 0.1);
    }
    
    /* Remove any default white backgrounds */
    .main .block-container {
        background: transparent;
    }
    </style>
    """, unsafe_allow_html=True)

# Function to display the PDF of a given file
def displayPDF(file):
    # Reading the uploaded file
    base64_pdf = base64.b64encode(file.read()).decode('utf-8')
    # Embedding PDF in HTML with better styling
    pdf_display = f'''
    <div style="border: 1px solid #3a5998; border-radius: 10px; overflow: hidden; 
                box-shadow: 0 4px 15px rgba(30, 60, 114, 0.2);">
        <iframe src="data:application/pdf;base64,{base64_pdf}" width="100%" height="500" type="application/pdf"></iframe>
    </div>
    '''
    # Displaying the PDF
    st.markdown(pdf_display, unsafe_allow_html=True)

# Function to display chat messages with custom styling
def display_chat_message(role, content):
    if role == "user":
        st.markdown(f'<div class="user-message">� <strong>You:</strong><br>{content}</div>', unsafe_allow_html=True)
    else:
        st.markdown(f'<div class="assistant-message">🤖 <strong>AI Assistant:</strong><br>{content}</div>', unsafe_allow_html=True)

# Initialize session_state variables if not already present
if 'temp_pdf_path' not in st.session_state:
    st.session_state['temp_pdf_path'] = None

if 'chatbot_manager' not in st.session_state:
    st.session_state['chatbot_manager'] = None

if 'messages' not in st.session_state:
    st.session_state['messages'] = []

# Set the page configuration to wide layout and add a title
st.set_page_config(
    page_title="🤖 Document Buddy - AI Assistant",
    layout="wide",
    initial_sidebar_state="expanded",
    page_icon="🤖"
)

# Load custom CSS
load_css()

# Enhanced Sidebar
with st.sidebar:
    st.markdown("## 🤖 Document Buddy")
    st.markdown("*AI Assistant by Anirban Halder*")
    st.markdown("---")
    
    # Navigation Menu with better styling
    st.markdown("### 🧭 Navigation")
    menu = ["🏠 Home", "💬 Chat Assistant", "📧 Contact"]
    choice = st.selectbox("Choose your destination", menu, label_visibility="collapsed")
    
    st.markdown("---")
    
    # Quick stats
    if 'messages' in st.session_state:
        msg_count = len(st.session_state['messages'])
        st.metric("💬 Total Messages", msg_count)
    
    if 'chatbot_manager' in st.session_state and st.session_state['chatbot_manager']:
        st.success("🟢 AI Assistant Ready")
    else:
        st.info("🔄 Upload PDF to activate AI")

# Home Page
if choice == "🏠 Home":
    # Main header with gradient
    st.markdown('<div class="main-header"><h1>🤖 Document Buddy</h1><p>Transform your documents into interactive conversations with AI</p></div>', unsafe_allow_html=True)
    
    # Feature cards
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("""
        <div class="feature-card feature-card-1">
            <h3>📄 Upload</h3>
            <p>Easy PDF document upload</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="feature-card feature-card-2">
            <h3>🧠 Process</h3>
            <p>AI-powered text analysis</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="feature-card feature-card-3">
            <h3>💬 Chat</h3>
            <p>Interactive conversations</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown("""
        <div class="feature-card feature-card-4">
            <h3>🚀 Insights</h3>
            <p>Get instant answers</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Instructions
    st.markdown("## 🚀 Getting Started")
    st.markdown("""
    1. **📄 Upload Your PDF**: Navigate to the Chat Assistant and upload your document
    2. **🧠 Create Embeddings**: Process your document for AI understanding
    3. **💬 Start Chatting**: Ask questions and get intelligent responses
    4. **🎯 Get Insights**: Extract valuable information from your documents
    """)

# Chat Assistant Page (Enhanced)
elif choice == "💬 Chat Assistant":
    st.markdown('<div class="main-header"><h1>💬 AI Chat Assistant</h1><p>Upload, process, and chat with your documents</p></div>', unsafe_allow_html=True)
    
    # Create two main columns - left for controls, right for chat
    col_left, col_right = st.columns([1, 2])

    # Left Column: File Upload and Processing
    with col_left:
        # File Upload Section
        with st.container():
            st.markdown("### 📂 Document Upload")
            uploaded_file = st.file_uploader("Choose a PDF file", type=["pdf"], 
                                           help="Upload a PDF document to start chatting")
            
            if uploaded_file is not None:
                st.success("📄 File uploaded successfully!")
                
                # Display file info in a nice format
                st.markdown(f"""
                <div class="file-info">
                    <strong>📄 {uploaded_file.name}</strong><br>
                    <small>Size: {uploaded_file.size:,} bytes</small>
                </div>
                """, unsafe_allow_html=True)
                
                # Save the uploaded file
                temp_pdf_path = "temp.pdf"
                with open(temp_pdf_path, "wb") as f:
                    f.write(uploaded_file.getbuffer())
                st.session_state['temp_pdf_path'] = temp_pdf_path
                
                # PDF Preview
                with st.expander("👁️ Preview Document", expanded=False):
                    displayPDF(uploaded_file)

        st.markdown("---")
        
        # Embeddings Section
        with st.container():
            st.markdown("### 🧠 AI Processing")
            
            if st.session_state.get('temp_pdf_path') is None:
                st.info("📄 Please upload a PDF first")
                process_btn = st.button("🧠 Process Document", disabled=True)
            else:
                process_btn = st.button("🧠 Process Document", type="primary")
            
            if process_btn and st.session_state.get('temp_pdf_path'):
                try:
                    with st.spinner("🔄 Processing document with AI..."):
                        progress_bar = st.progress(0)
                        
                        # Initialize the EmbeddingsManager
                        progress_bar.progress(20)
                        embeddings_manager = EmbeddingsManager(
                            model_name="BAAI/bge-small-en",
                            device="cpu",
                            encode_kwargs={"normalize_embeddings": True},
                            persist_directory="chroma_db_folder"
                        )
                        
                        progress_bar.progress(50)
                        # Create embeddings
                        result = embeddings_manager.create_embeddings(st.session_state['temp_pdf_path'])
                        progress_bar.progress(80)
                        
                        # Initialize the ChatbotManager
                        if st.session_state['chatbot_manager'] is None:
                            st.session_state['chatbot_manager'] = ChatbotManager(
                                model_name="BAAI/bge-small-en",
                                device="cpu",
                                encode_kwargs={"normalize_embeddings": True},
                                llm_model="llama3.2:3b",
                                llm_temperature=0.7,
                                persist_directory="chroma_db_folder"
                            )
                        progress_bar.progress(100)
                        
                    st.success("✅ Document processed successfully!")
                    st.balloons()
                    
                except Exception as e:
                    st.error(f"❌ Error: {e}")

    # Right Column: Chat Interface
    with col_right:
        st.markdown("### 💬 Chat Interface")
        
        if st.session_state.get('chatbot_manager') is None:
            st.markdown("""
            <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                       padding: 2rem; border-radius: 10px; text-align: center; color: white;">
                <h3>🤖 AI Assistant Waiting</h3>
                <p>Upload and process a document to start chatting!</p>
            </div>
            """, unsafe_allow_html=True)
        else:
            # Display chat history
            for msg in st.session_state.messages:
                with st.chat_message(msg["role"]):
                    st.markdown(msg["content"])

            # Chat input at the bottom
            if user_input := st.chat_input("What is up?"):
                st.session_state.messages.append({"role": "user", "content": user_input})
                with st.chat_message("user"):
                    st.markdown(user_input)
                
                with st.chat_message("assistant"):
                    message_placeholder = st.empty()
                    full_response = ""
                    with st.spinner("🤖 AI is thinking..."):
                        try:
                            response = st.session_state['chatbot_manager'].get_response(user_input)
                            full_response += response
                            message_placeholder.markdown(full_response + "▌")
                        except Exception as e:
                            error_msg = f"⚠️ Sorry, I encountered an error: {e}"
                            full_response += error_msg
                    message_placeholder.markdown(full_response)
                st.session_state.messages.append({"role": "assistant", "content": full_response})
            
            # Clear chat button
            if st.session_state.get('messages'):
                if st.button("🗑️ Clear Chat", type="secondary"):
                    st.session_state['messages'] = []
                    st.rerun()

# Contact Page (Enhanced)
elif choice == "� Contact":
    st.markdown('<div class="main-header"><h1>📊 Document Analytics</h1><p>Insights about your conversations</p></div>', unsafe_allow_html=True)
    
    if st.session_state.get('messages'):
        # Statistics
        total_messages = len(st.session_state['messages'])
        user_messages = len([msg for msg in st.session_state['messages'] if msg['role'] == 'user'])
        ai_messages = len([msg for msg in st.session_state['messages'] if msg['role'] == 'assistant'])
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("💬 Total Messages", total_messages)
        with col2:
            st.metric("👤 Your Messages", user_messages)
        with col3:
            st.metric("🤖 AI Responses", ai_messages)
            
        # Message history
        st.markdown("### 📝 Conversation History")
        for i, msg in enumerate(st.session_state['messages']):
            with st.expander(f"{'👤' if msg['role'] == 'user' else '🤖'} Message {i+1}"):
                st.write(msg['content'])
    else:
        st.info("💬 No conversations yet. Start chatting to see analytics!")

# Contact Page (Enhanced)
elif choice == "📧 Contact":
    st.markdown('<div class="main-header"><h1>� Contact & Support</h1><p>Get in touch with our team</p></div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                   padding: 2rem; border-radius: 10px; color: white; margin: 1rem 0;">
            <h3>📧 Email Support</h3>
            <p>For technical support and questions:</p>
            <a href="mailto:aianytime07@gmail.com" style="color: #fff; text-decoration: none;">
                <strong>📬 aianytime07@gmail.com</strong>
            </a>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div style="background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%); 
                   padding: 2rem; border-radius: 10px; color: white; margin: 1rem 0;">
            <h3>🛠️ GitHub Repository</h3>
            <p>Contribute to the project:</p>
            <a href="https://github.com/AIAnytime/Document-Buddy-App" style="color: #fff; text-decoration: none;">
                <strong>🔗 View on GitHub</strong>
            </a>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("### 💡 Quick Tips")
        st.info("📄 **PDF Upload**: Ensure your PDF is text-based, not scanned images")
        st.info("🧠 **Processing**: Wait for embeddings to complete before chatting")
        st.info("💬 **Chat**: Ask specific questions about your document content")
        st.info("🚀 **Performance**: Smaller PDFs process faster")

# Enhanced Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; padding: 2rem; background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%); 
           border-radius: 10px; color: white; margin-top: 2rem; box-shadow: 0 4px 15px rgba(30, 60, 114, 0.3);">
    <h4>🤖 Document Buddy - AI Assistant</h4>
    <p>Powered by Llama 3.2 🦙 | ChromaDB 📊 | Streamlit ⚡</p>
    <p>© 2025 Anirban Halder. Made with ❤️ for document intelligence.</p>
</div>
""", unsafe_allow_html=True)
