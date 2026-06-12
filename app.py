import streamlit as st
from sqlalchemy.orm import Session

from db.connection import engine
from search.engine import search_documents


# --------------------------------
# PAGE CONFIG
# --------------------------------

st.set_page_config(
    page_title="SERVIR Legal Search",
    page_icon="⚖️",
    layout="wide",
)

# --------------------------------
# CUSTOM CSS
# --------------------------------

custom_css = """
<style>
    /* Change focus outline/contour to light blue for text inputs and selectboxes */
    div[data-baseweb="input"]:focus-within, 
    div[data-baseweb="select"] > div:focus-within {
        border-color: #87CEFA !important; /* Light blue hex */
        box-shadow: 0 0 0 1px #87CEFA !important;
    }

    /* Change cursor to a pointer when hovering over the selectbox */
    div[data-baseweb="select"], 
    div[data-baseweb="select"] > div, 
    div[data-baseweb="select"] input {
        cursor: pointer !important;
    }
</style>
"""
st.markdown(custom_css, unsafe_allow_html=True)

# --------------------------------
# SESSION STATE
# --------------------------------

if "page" not in st.session_state:
    st.session_state.page = 1

# --------------------------------
# HEADER
# --------------------------------

st.title("⚖️ SERVIR Legal Search Engine")
st.caption(
    "Search resolutions and technical reports from SERVIR."
)

# --------------------------------
# SEARCH FORM
# --------------------------------

with st.form("search_form"):

    query = st.text_input(
        "Search",
        placeholder='Example: "procedimiento disciplinario" OR sancion'
    )

    doc_type = st.selectbox(
        "Document type",
        [
            "all",
            "resolution",
            "report",
        ]
    )

    submitted = st.form_submit_button("Search")

if submitted:
    st.session_state.page = 1

# --------------------------------
# RESULTS
# --------------------------------

if query:

    try:

        with Session(engine) as db:

            results = search_documents(
                db_session=db,
                user_query=query,
                doc_type=doc_type,
                page=st.session_state.page,
            )

        total = results["total"]
        pages = results["pages"]

        st.success(
            f"Found {total:,} matching documents"
        )

        st.write("")

        # ------------------------
        # DOCUMENT RESULTS
        # ------------------------

        for document in results["documents"]:

            st.subheader(document["title"])

            col1, col2 = st.columns([1, 4])

            with col1:
                st.caption(document["doc_type"])

            with col2:
                st.link_button(
                    "Open PDF",
                    document["link"]
                )

            if document["snippets"]:

                with st.expander("Preview"):

                    for snippet in document["snippets"]:
                        st.markdown(
                            f"...{snippet}...",
                            unsafe_allow_html=True
                        )

            st.divider()

        # ------------------------
        # PAGINATION
        # ------------------------

        if pages > 1:

            prev_col, center_col, next_col = st.columns([1, 2, 1])

            with prev_col:

                if st.button(
                    "⬅ Previous",
                    disabled=st.session_state.page <= 1,
                ):
                    st.session_state.page -= 1
                    st.rerun()

            with center_col:

                st.markdown(
                    f"""
                    <div style="text-align:center;">
                        Page {results["page"]} of {pages}
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

            with next_col:

                if st.button(
                    "Next ➡",
                    disabled=st.session_state.page >= pages,
                ):
                    st.session_state.page += 1
                    st.rerun()

    except ValueError as e:

        st.error(str(e))

    except Exception as e:

        st.error(
            "An unexpected error occurred."
        )

        st.exception(e)

# --------------------------------
# SIDEBAR
# --------------------------------

with st.sidebar:

    st.header("About")

    st.markdown(
        """
        This search engine indexes SERVIR documents using:

        - SQLite FTS5
        - SQLAlchemy
        - PDF text extraction
        - Query parsing
        - Snippet generation
        """
    )

    st.divider()

    st.markdown(
        """
        **Supported queries**

        Examples:

        - jurado AND sentencia
        - sancion OR destitucion
        - "procedimiento disciplinario"
        """
    )