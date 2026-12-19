
import streamlit as st


COURSES = [
    {
        "title": "Python Programming",
        "category": "Programming",
        "level": "Beginner",
        "duration": "6 Weeks",
        "icon": "🐍",
        "description": "Learn Python fundamentals, variables, loops, functions and object-oriented programming."
    },
    {
        "title": "Web Development",
        "category": "Programming",
        "level": "Intermediate",
        "duration": "8 Weeks",
        "icon": "🌐",
        "description": "Build modern websites using HTML, CSS and JavaScript."
    },
    {
        "title": "Artificial Intelligence",
        "category": "Technology",
        "level": "Intermediate",
        "duration": "10 Weeks",
        "icon": "🤖",
        "description": "Explore AI concepts, machine learning and intelligent applications."
    },
    {
        "title": "Data Science",
        "category": "Technology",
        "level": "Advanced",
        "duration": "12 Weeks",
        "icon": "📊",
        "description": "Learn data analysis, visualisation and practical data science techniques."
    },
    {
        "title": "Database Management",
        "category": "Technology",
        "level": "Beginner",
        "duration": "5 Weeks",
        "icon": "🗄️",
        "description": "Understand databases, SQL queries and database design."
    },
    {
        "title": "Communication Skills",
        "category": "Personal Development",
        "level": "Beginner",
        "duration": "4 Weeks",
        "icon": "💬",
        "description": "Improve communication, presentation and professional skills."
    }
]


def courses_page():

    st.title("📚 Explore Courses")

    st.write(
        "Discover courses, develop new skills "
        "and continue your learning journey."
    )

    st.divider()

    # INITIALIZE ENROLLED COURSES

    if "enrolled_courses" not in st.session_state:
        st.session_state.enrolled_courses = []

    # COURSE STATISTICS

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Available Courses",
        len(COURSES)
    )

    col2.metric(
        "My Enrolled Courses",
        len(st.session_state.enrolled_courses)
    )

    col3.metric(
        "Course Categories",
        len(set(course["category"] for course in COURSES))
    )

    st.divider()

    # SEARCH AND FILTER

    st.subheader("Find Your Course")

    search = st.text_input(
        "🔍 Search courses",
        placeholder="Search by course name..."
    )

    categories = [
        "All",
        "Programming",
        "Technology",
        "Personal Development"
    ]

    category = st.selectbox(
        "Choose a category",
        categories
    )

    filtered_courses = []

    for course in COURSES:

        matches_search = (
            search.lower() in course["title"].lower()
            or search.lower() in course["description"].lower()
        )

        matches_category = (
            category == "All"
            or course["category"] == category
        )

        if matches_search and matches_category:
            filtered_courses.append(course)

    st.divider()

    # DISPLAY COURSES

    st.subheader("Available Learning Paths")

    if not filtered_courses:

        st.info("No courses found. Try another search.")

    else:

        for start in range(0, len(filtered_courses), 2):

            columns = st.columns(2)

            for column, course in zip(
                columns,
                filtered_courses[start:start + 2]
            ):

                with column:

                    with st.container(border=True):

                        st.markdown(
                            f"## {course['icon']} {course['title']}"
                        )

                        st.caption(course["category"])

                        st.write(course["description"])

                        col_a, col_b = st.columns(2)

                        col_a.caption(
                            f"📈 {course['level']}"
                        )

                        col_b.caption(
                            f"⏱️ {course['duration']}"
                        )

                        if course["title"] in st.session_state.enrolled_courses:

                            st.success("✓ Already Enrolled")

                        else:

                            if st.button(
                                "Enroll Now →",
                                key=f"enroll_{course['title']}",
                                use_container_width=True
                            ):

                                st.session_state.enrolled_courses.append(
                                    course["title"]
                                )

                                st.success(
                                    f"Successfully enrolled in {course['title']}!"
                                )

                                st.rerun()

    # MY ENROLLED COURSES

    st.divider()

    st.subheader("🎓 My Enrolled Courses")

    if st.session_state.enrolled_courses:

        for course_name in st.session_state.enrolled_courses:

            st.markdown(
                f"✅ **{course_name}**"
            )

    else:

        st.info(
            "You haven't enrolled in any courses yet. "
            "Explore the courses above to get started."
        )
