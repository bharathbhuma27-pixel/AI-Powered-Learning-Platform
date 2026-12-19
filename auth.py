
import streamlit as st

from database import register_user, login_user


def authentication_page():

    # MAIN BACKGROUND
    st.markdown("""
        <div style="
            text-align:center;
            padding:25px 0 10px 0;
        ">
            <div style="
                font-size:42px;
                font-weight:800;
                color:#4f46e5;
            ">
                🎓 EduAI
            </div>
            <p style="color:#64748b;font-size:16px;">
                Your Intelligent Learning Companion
            </p>
        </div>
    """, unsafe_allow_html=True)

    # AUTHENTICATION LAYOUT
    left, center, right = st.columns([1, 1.5, 1])

    with center:

        st.markdown("""
            <div style="
                background:white;
                padding:22px;
                border-radius:18px;
                text-align:center;
                border:1px solid #e5e7eb;
            ">
                <h2 style="color:#312e81;">
                    Welcome to EduAI
                </h2>
                <p>
                    Learn smarter. Grow faster.
                </p>
            </div>
        """, unsafe_allow_html=True)

        st.write("")

        # LOGIN / REGISTER SWITCH
        choice = st.radio(
            "Choose an option",
            ["Login", "Register"],
            horizontal=True,
            label_visibility="collapsed"
        )

        st.write("")

        # LOGIN PAGE
        if choice == "Login":

            st.subheader("Welcome Back 👋")
            st.caption("Login to continue your learning journey.")

            with st.form("login_form"):

                email = st.text_input(
                    "Email address",
                    placeholder="Enter your email"
                )

                password = st.text_input(
                    "Password",
                    type="password",
                    placeholder="Enter your password"
                )

                submit = st.form_submit_button(
                    "Login to EduAI",
                    use_container_width=True
                )

                if submit:

                    if not email or not password:
                        st.error("Please enter your email and password.")

                    else:

                        user = login_user(email, password)

                        if user:

                            st.session_state.logged_in = True
                            st.session_state.user = user
                            st.session_state.page = "Dashboard"

                            st.success("Login successful!")
                            st.rerun()

                        else:
                            st.error(
                                "Invalid email or password."
                            )

        # REGISTRATION PAGE
        else:

            st.subheader("Create Your Account ✨")
            st.caption("Join EduAI and start learning today.")

            with st.form("register_form"):

                name = st.text_input(
                    "Full name",
                    placeholder="Enter your full name"
                )

                email = st.text_input(
                    "Email address",
                    placeholder="Enter your email"
                )

                password = st.text_input(
                    "Create password",
                    type="password",
                    placeholder="Minimum 8 characters"
                )

                confirm_password = st.text_input(
                    "Confirm password",
                    type="password",
                    placeholder="Re-enter your password"
                )

                submit = st.form_submit_button(
                    "Create Account",
                    use_container_width=True
                )

                if submit:

                    if not name or not email or not password:
                        st.error("Please complete all required fields.")

                    elif "@" not in email or "." not in email:
                        st.error("Please enter a valid email address.")

                    elif len(password) < 8:
                        st.error(
                            "Password must contain at least 8 characters."
                        )

                    elif password != confirm_password:
                        st.error("Passwords do not match.")

                    else:

                        success = register_user(
                            name,
                            email,
                            password
                        )

                        if success:

                            st.success(
                                "Account created successfully! "
                                "Please login."
                            )

                        else:

                            st.error(
                                "This email is already registered. "
                                "Please use another email."
                            )

        st.write("")

        st.markdown("""
            <div style="
                text-align:center;
                color:#94a3b8;
                font-size:12px;
                padding:15px;
            ">
                © 2026 EduAI | Intelligent Learning Platform
            </div>
        """, unsafe_allow_html=True)
