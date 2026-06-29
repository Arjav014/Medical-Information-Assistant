# app.py: Streamlit frontend application for Medical Information Assistant (MIA)
import streamlit as st
import json
import streamlit.components.v1 as components
import rag
import utils
import prompt

# Load environment variables and set up logging
utils.load_env()
logger = utils.get_logger("app")

# Page Configuration
st.set_page_config(
    page_title="Medical Information Assistant (MIA)",
    page_icon="🏥",
    layout="centered"
)

# Load the vector store once using st.cache_resource
@st.cache_resource
def get_cached_vector_store():
    try:
        return rag.load_vector_store()
    except Exception as e:
        logger.error(f"Error loading vector store: {e}")
        return None

db = get_cached_vector_store()

# Error handling if vector store is missing
if db is None:
    st.error("⚠️ FAISS vector store database not found.")
    st.markdown(
        """
        The ingestion pipeline has not been executed yet. To build the vector store:
        1. Ensure your medical documents are inside the `data/` folder.
        2. Run the ingestion command in your terminal:
           ```bash
           python ingest.py
           ```
        3. Refresh this page once ingestion is complete.
        """
    )
    st.stop()

# Initialize session state for messages and card search
if "messages" not in st.session_state:
    st.session_state.messages = []
if "current_query" not in st.session_state:
    st.session_state.current_query = None

# Custom CSS Injection for healthcare-themed UI and card hover micro-animations
st.markdown("""
<style>
/* Load Google Fonts */
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&family=Inter:wght@300;400;500;600&display=swap');

/* Typography customization */
html, body, [class*="css"], .stApp {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
}
h1, h2, h3, h4, h5, h6 {
    font-family: 'Outfit', sans-serif !important;
}

/* Custom Gradient Accent Bar */
.accent-bar {
    height: 6px;
    background: linear-gradient(90deg, #0D9488 0%, #0284C7 100%);
    border-radius: 3px;
    margin-bottom: 2rem;
}

/* Landing Page Headings */
.main-title {
    text-align: center;
    color: #0F172A;
    font-weight: 700;
    margin-top: 1.5rem;
    margin-bottom: 0.25rem;
}
.sub-title {
    text-align: center;
    color: #64748B;
    font-size: 1.1rem;
    margin-bottom: 2.5rem;
}

/* Quick Cards styling */
.quick-card-container div.stButton > button {
    width: 100%;
    text-align: left;
    background-color: #FFFFFF;
    color: #1E293B;
    border: 1px solid #E2E8F0;
    border-radius: 16px;
    padding: 1.25rem;
    font-size: 0.95rem;
    font-weight: 500;
    box-shadow: 0 1px 3px 0 rgba(0, 0, 0, 0.05);
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    white-space: normal;
    min-height: 90px;
    display: flex;
    align-items: center;
    line-height: 1.4;
}
.quick-card-container div.stButton > button:hover {
    border-color: #0D9488;
    background-color: #F0FDF4;
    color: #0D9488;
    transform: translateY(-3px);
    box-shadow: 0 10px 15px -3px rgba(13, 148, 136, 0.1), 0 4px 6px -4px rgba(13, 148, 136, 0.05);
}
.quick-card-container div.stButton > button:active {
    transform: translateY(-1px);
}

/* Chat bubble aesthetics */
[data-testid="stChatMessage"] {
    border-radius: 16px !important;
    padding: 1.25rem !important;
    margin-bottom: 1.25rem !important;
    border: 1px solid #E2E8F0 !important;
    box-shadow: 0 1px 2px 0 rgba(0, 0, 0, 0.01) !important;
    transition: box-shadow 0.2s ease-in-out;
}
[data-testid="stChatMessage"]:hover {
    box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05), 0 2px 4px -1px rgba(0, 0, 0, 0.02) !important;
}

/* Sidebar Custom Styling */
section[data-testid="stSidebar"] {
    background-color: #F8FAFC;
    border-right: 1px solid #E2E8F0;
}
</style>
""", unsafe_allow_html=True)

# Accent Bar
st.markdown('<div class="accent-bar"></div>', unsafe_allow_html=True)

# Sidebar - Settings Panel
with st.sidebar:
    st.markdown("<h2 style='color: #0D9488; margin-top: 0;'>🏥 MIA Settings</h2>", unsafe_allow_html=True)
    st.write("Configure the RAG parameters and session state below.")
    
    st.markdown("---")
    
    # RAG Mode selector
    rag_mode = st.selectbox(
        "RAG Mode",
        options=["Advanced (Ensemble + Reranking)", "Basic (FAISS Search Only)"],
        index=0,
        help="Advanced mode utilizes hybrid sparse/dense search and cross-encoder re-ranking for higher accuracy."
    )
    mode_arg = "advanced" if "Advanced" in rag_mode else "basic"
    
    # Category Filter selector
    category_option = st.selectbox(
        "Filter Category",
        options=[
            "All Categories",
            "Diseases",
            "Symptoms",
            "Medicines",
            "First Aid",
            "Guidelines"
        ],
        index=0,
        help="Limit search context to a specific medical topic category."
    )
    category_map = {
        "All Categories": None,
        "Diseases": "diseases",
        "Symptoms": "symptoms",
        "Medicines": "medicines",
        "First Aid": "first_aid",
        "Guidelines": "guidelines"
    }
    category_arg = category_map[category_option]
    
    st.markdown("---")
    
    # Clear Session History
    if st.button("🗑️ Clear Chat History", use_container_width=True):
        st.session_state.messages = []
        st.session_state.current_query = None
        st.rerun()
        
    st.markdown("---")
    
    # Sidebar Info Banner
    st.markdown(
        """
        <div style='background-color: #EFF6FF; border-left: 4px solid #3B82F6; padding: 0.75rem; border-radius: 0.375rem;'>
            <h5 style='margin: 0; color: #1E3A8A; font-weight: 600;'>ℹ️ About MIA</h5>
            <p style='margin: 0.25rem 0 0 0; font-size: 0.85rem; color: #1E40AF; line-height: 1.4;'>
                This Medical Information Assistant answers questions by retrieving factual knowledge from verified clinical guidelines.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

# Render Chat History or Landing Page
if len(st.session_state.messages) > 0:
    for idx_msg, msg in enumerate(st.session_state.messages):
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
            
            # Additional features for assistant messages
            if msg["role"] == "assistant":
                # Grounded Citations
                sources = msg.get("sources", [])
                if sources:
                    with st.expander("📚 Show Sources"):
                        for idx_src, src in enumerate(sources):
                            source_path = src["source"]
                            # Clean 'data/' prefix if present
                            if source_path.startswith("data/"):
                                source_path = source_path[5:]
                            
                            st.markdown(f"**Source {idx_src+1}:** `{source_path}`  \n**Section Header:** *{src['title']}*")
                            st.markdown(f"> {src['content']}")
                            if idx_src < len(sources) - 1:
                                st.markdown("---")
                
                # Response Utilities (Download Report and Copy Response)
                query_text = "Unknown Query"
                if idx_msg > 0 and st.session_state.messages[idx_msg - 1]["role"] == "user":
                    query_text = st.session_state.messages[idx_msg - 1]["content"]
                
                # Compile Report Text
                report_text = (
                    f"MEDICAL INFORMATION ASSISTANT (MIA) - REPORT\n"
                    f"==============================================\n\n"
                    f"Query:\n{query_text}\n\n"
                    f"Response:\n{msg['content']}\n\n"
                )
                if sources:
                    report_text += "Cited Sources:\n"
                    for idx_src, src in enumerate(sources):
                        source_path = src["source"]
                        if source_path.startswith("data/"):
                            source_path = source_path[5:]
                        report_text += f"[{idx_src+1}] File: {source_path} | Section: {src['title']}\n"
                        report_text += f"    Content Snippet: {src['content']}\n\n"
                
                # Render utility columns
                cols_btn = st.columns([0.35, 0.35, 0.3])
                with cols_btn[0]:
                    st.download_button(
                        label="📥 Download Report",
                        data=report_text,
                        file_name=f"mia_report_{idx_msg}.txt",
                        mime="text/plain",
                        key=f"dl_{idx_msg}"
                    )
                with cols_btn[1]:
                    # Escape the markdown text safely for JavaScript injection
                    escaped_response = json.dumps(msg["content"])
                    js_copy_btn = """
                    <button id="copy-btn-MSG_ID" style="
                        background-color: #FFFFFF;
                        color: #1E293B;
                        border: 1px solid #E2E8F0;
                        border-radius: 8px;
                        cursor: pointer;
                        font-family: 'Inter', -apple-system, sans-serif;
                        font-size: 14px;
                        font-weight: 500;
                        height: 38px;
                        width: 100%;
                        display: flex;
                        align-items: center;
                        justify-content: center;
                        transition: background-color 0.2s, border-color 0.2s;
                    ">📋 Copy Response</button>
                    <script>
                    document.getElementById('copy-btn-MSG_ID').addEventListener('click', function() {
                        const text = ESCAPED_RESPONSE;
                        if (navigator.clipboard && navigator.clipboard.writeText) {
                            navigator.clipboard.writeText(text).then(function() {
                                const btn = document.getElementById('copy-btn-MSG_ID');
                                btn.innerHTML = '✅ Copied!';
                                btn.style.borderColor = '#0D9488';
                                btn.style.color = '#0D9488';
                                setTimeout(() => { 
                                    btn.innerHTML = '📋 Copy Response'; 
                                    btn.style.borderColor = '#E2E8F0';
                                    btn.style.color = '#1E293B';
                                }, 2000);
                            }).catch(function(err) {
                                fallbackCopy(text);
                            });
                        } else {
                            fallbackCopy(text);
                        }
                    });
                    function fallbackCopy(text) {
                        const textArea = document.createElement("textarea");
                        textArea.value = text;
                        document.body.appendChild(textArea);
                        textArea.select();
                        try {
                            document.execCommand('copy');
                            const btn = document.getElementById('copy-btn-MSG_ID');
                            btn.innerHTML = '✅ Copied!';
                            btn.style.borderColor = '#0D9488';
                            btn.style.color = '#0D9488';
                            setTimeout(() => { 
                                btn.innerHTML = '📋 Copy Response'; 
                                btn.style.borderColor = '#E2E8F0';
                                btn.style.color = '#1E293B';
                            }, 2000);
                        } catch (err) {
                            console.error('Copy fallback failed', err);
                        }
                        document.body.removeChild(textArea);
                    }
                    </script>
                    """.replace("MSG_ID", str(idx_msg)).replace("ESCAPED_RESPONSE", escaped_response)
                    components.html(js_copy_btn, height=45)
else:
    # Landing Screen
    st.markdown("<h1 class='main-title'>🏥 Medical Information Assistant</h1>", unsafe_allow_html=True)
    st.markdown("<p class='sub-title'>Your intelligent clinical reference assistant</p>", unsafe_allow_html=True)
    
    st.markdown("### How can I help you today?")
    
    # 2x2 Grid of Quick Cards
    cols = st.columns(2)
    with cols[0]:
        st.markdown('<div class="quick-card-container">', unsafe_allow_html=True)
        if st.button("🔥 What should I do for a minor burn?", key="card_burn"):
            st.session_state.current_query = "What should I do for a minor burn?"
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)
        
        st.markdown('<div class="quick-card-container">', unsafe_allow_html=True)
        if st.button("🤕 I have a mild headache and fever. What could it be?", key="card_headache"):
            st.session_state.current_query = "I have a mild headache and fever. What could it be?"
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)
        
    with cols[1]:
        st.markdown('<div class="quick-card-container">', unsafe_allow_html=True)
        if st.button("💊 Explain the common side effects of Paracetamol.", key="card_paracetamol"):
            st.session_state.current_query = "Explain the common side effects of Paracetamol."
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)
        
        st.markdown('<div class="quick-card-container">', unsafe_allow_html=True)
        if st.button("❤️ What are the key lifestyle changes for managing Hypertension?", key="card_hypertension"):
            st.session_state.current_query = "What are the key lifestyle changes for managing Hypertension?"
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

# Chat input from user
user_input = st.chat_input("Ask MIA a medical question...")

# Determine if we have a query to process
query_to_process = None
if user_input:
    query_to_process = user_input
elif st.session_state.current_query:
    query_to_process = st.session_state.current_query
    # Reset current_query to prevent infinite rerun loops
    st.session_state.current_query = None

# If there is a query, append it to conversation history and rerun
if query_to_process:
    st.session_state.messages.append({"role": "user", "content": query_to_process})
    st.rerun()

# Run the RAG query execution block if the last message is from the user
if len(st.session_state.messages) > 0 and st.session_state.messages[-1]["role"] == "user":
    query = st.session_state.messages[-1]["content"]
    
    with st.chat_message("assistant"):
        with st.spinner("MIA is searching and compiling medical databases..."):
            try:
                response, retrieved_docs = rag.query_rag_pipeline(
                    db,
                    query,
                    mode=mode_arg,
                    category_filter=category_arg
                )
            except Exception as e:
                logger.error(f"Error executing query_rag_pipeline: {e}")
                response = (
                    "### Possible Associations\n"
                    "An unexpected error occurred while executing the search query. "
                    "This could be due to API connection limits or service availability.\n\n"
                    "### Recommended Self-Care & Info\n"
                    "Please try submitting your query again. If the problem persists, verify your connectivity.\n\n"
                    f"### ⚠️ Important Disclaimer\n{prompt.STANDARD_DISCLAIMER}"
                )
                retrieved_docs = []
        
        # Structure the sources for persistence
        sources = []
        for doc in retrieved_docs:
            sources.append({
                "source": doc.metadata.get("source", "Unknown Source"),
                "title": doc.metadata.get("title", "Untitled Section"),
                "content": doc.page_content
            })
            
        # Append response to messages
        st.session_state.messages.append({
            "role": "assistant",
            "content": response,
            "sources": sources
        })
        
        # Rerun to refresh page and display widgets (copy, download, expander) under the new message
        st.rerun()
