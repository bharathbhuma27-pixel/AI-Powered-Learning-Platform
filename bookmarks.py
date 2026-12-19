
import streamlit as st


def bookmarks_page():

    st.title("🔖 My Bookmarks")

    st.write(
        "Save important learning topics and resources "
        "so you can revisit them anytime."
    )

    st.divider()

    # INITIALIZE BOOKMARKS

    if "bookmarks" not in st.session_state:
        st.session_state.bookmarks = []

    # ADD NEW BOOKMARK

    st.subheader("✨ Add a Bookmark")

    with st.form("bookmark_form"):

        title = st.text_input(
            "Bookmark title",
            placeholder="Example: Python Functions"
        )

        category = st.selectbox(
            "Select category",
            [
                "Programming",
                "Artificial Intelligence",
                "Data Science",
                "Mathematics",
                "General Learning",
                "Other"
            ]
        )

        description = st.text_area(
            "Description or important notes",
            placeholder="Write something important to remember..."
        )

        submitted = st.form_submit_button(
            "＋ Save Bookmark",
            use_container_width=True
        )

        if submitted:

            if not title.strip():

                st.warning("Please enter a bookmark title.")

            else:

                bookmark = {
                    "title": title.strip(),
                    "category": category,
                    "description": description.strip()
                }

                st.session_state.bookmarks.append(bookmark)

                st.success("Bookmark saved successfully!")

                st.rerun()

    st.divider()

    # BOOKMARK STATISTICS

    bookmarks = st.session_state.bookmarks

    col1, col2 = st.columns(2)

    col1.metric(
        "Total Bookmarks",
        len(bookmarks)
    )

    col2.metric(
        "Categories",
        len(set(item["category"] for item in bookmarks))
    )

    st.divider()

    # SEARCH BOOKMARKS

    st.subheader("📚 Saved Resources")

    search = st.text_input(
        "🔍 Search bookmarks",
        placeholder="Search your saved topics..."
    )

    filtered = [
        item for item in bookmarks
        if search.lower() in item["title"].lower()
        or search.lower() in item["description"].lower()
        or search.lower() in item["category"].lower()
    ]

    if not filtered:

        st.info(
            "No bookmarks found. Save your first learning resource!"
        )

    else:

        for bookmark in filtered:

            with st.container(border=True):

                st.markdown(
                    f"### 🔖 {bookmark['title']}"
                )

                st.caption(bookmark["category"])

                if bookmark["description"]:
                    st.write(bookmark["description"])

                if st.button(
                    "🗑️ Remove Bookmark",
                    key=f"remove_{bookmarks.index(bookmark)}"
                ):

                    st.session_state.bookmarks.remove(bookmark)

                    st.rerun()

    # DOWNLOAD BOOKMARKS

    if bookmarks:

        st.divider()

        export_text = "\n\n".join(
            [
                f"Title: {item['title']}\n"
                f"Category: {item['category']}\n"
                f"Notes: {item['description']}"
                for item in bookmarks
            ]
        )

        st.download_button(
            "⬇️ Download My Bookmarks",
            data=export_text,
            file_name="EduAI_Bookmarks.txt",
            mime="text/plain",
            use_container_width=True
        )
