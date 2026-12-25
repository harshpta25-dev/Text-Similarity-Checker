"""Web page for the checker. Run with:  streamlit run app.py"""


import streamlit as st
from similarity import compare, get_words


COMMON = {"a", "an", "the", "and", "or", "of", "to", "in", "on",
          "is", "are", "was", "it", "for", "with", "that", "this"}

st.set_page_config(page_title="Text Similarity Checker", layout="wide")
st.title("Text Similarity Checker")
st.write("Paste two texts to see how much wording they share.")

left, right = st.columns(2)
text1 = left.text_area("First text", height=250)
text2 = right.text_area("Second text", height=250)

if st.button("Compare texts", type="primary"):
    try:
        result = compare(text1, text2)
    except ValueError as error:
        st.warning(str(error))
    else:
        st.subheader(f"{result['verdict']}: {result['score']}%")
        st.progress(min(result["score"] / 100, 1.0))

        col1, col2, col3 = st.columns(3)
        col1.metric("Shared phrases", f"{result['phrase']}%")
        col2.metric("Same word order", f"{result['order']}%")
        col3.metric("Same vocabulary", f"{result['vocabulary']}%")

        st.subheader("Analysis")
        words1 = get_words(text1)
        words2 = get_words(text2)
        copied = sum(len(p.split()) for p in result["passages"])

        if result["passages"]:
            st.write(f"{copied} words are in matching passages: "
                     f"{copied / len(words1):.0%} of the first text and "
                     f"{copied / len(words2):.0%} of the second.")
            for number, passage in enumerate(result["passages"], 1):
                st.info(f"Match {number} ({len(passage.split())} words): {passage}")
        else:
            st.success("No copied passages: no matching run of 3 or more words found.")

        shared = sorted((set(words1) & set(words2)) - COMMON)
        st.write("**Words used in both texts:**", ", ".join(shared) or "none")