import logging
import streamlit as st
from sentence_transformers import SentenceTransformer, util

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("./logs/app.log"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


@st.cache_resource
def load_module():
    logger.info("Loading Sentence Transformer Model...")
    return SentenceTransformer('sentence-transformers/all-miniLM-L6-v2') 

model=load_module()

st.set_page_config(page_title="Semantic Similarity Checker", page_icon="")
st.title("Semantic Similarity Search")
st.markdown("""
Compare two sentences to see how closely their **meanings** align using Cosine Similarity.
""")

# Input layout
col1, col2 = st.columns(2)

with col1:
    prompt1 = st.text_area("Sentence 1", placeholder="Enter first sentence...", height=100)

with col2:
    prompt2 = st.text_area("Sentence 2", placeholder="Enter second sentence...", height=100)


if st.button("Compare Sentence", type="primary"):
    if prompt1 and prompt2:
        emb1=model.encode(prompt1,convert_to_tensor=True)
        emb2=model.encode(prompt2,convert_to_tensor=True)

        # Calculate Cosine Similarity
        # util.pytorch_cos_sim returns a matrix; we take the scalar value
        logger.info("Calculate Cosine Similarity")
        try:
            score=util.pytorch_cos_sim(emb1,emb2)
            if score > 0.5:
                st.success("Similar")
                logger.info(f"Comparison: Similar")
            else:
                st.error("Dissimilar")
                logger.info(f"Comparison: Dissimilar")
        except Exception as e:
                st.error(f"Error: {e}. The text might be too long for this model.")
                logger.error(f"Error loading models: {str(e)}")
                raise e
          
    else:
        st.warning("Please enter text in both fields to compare.")
        logger.warning("Please enter text in both fields to compare.")

        




