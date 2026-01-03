import streamlit as st
import whatsapp
import back
import matplotlib.pyplot as plt


st.set_page_config(
    page_title="WhatsApp Chat Analyzer",
    page_icon="💬",
    layout="wide"
)

plt.style.use("seaborn-v0_8-whitegrid")


st.markdown(
    """
    <div style="text-align:center;">
        <h1 style="color:#25D366;">💬 WhatsApp Chat Analyzer</h1>
        <p style="color:gray;">
            Analysis of my WhatsApp chat
        </p>
    </div>
    <hr>
    """,
    unsafe_allow_html=True
)


st.sidebar.title("📊 Chat Analyzer")
st.sidebar.markdown(
    "Upload a WhatsApp chat file exported **without media**."
)

uploaded_file = st.sidebar.file_uploader("Upload .txt file")


if uploaded_file is not None:
    byte_data = uploaded_file.getvalue()
    data = byte_data.decode("utf-8")
    data = whatsapp.preprocess(data)

    user_list = data['user'].unique().tolist()
    if 'Notification' in user_list:
        user_list.remove('Notification')
    user_list.sort()
    user_list.insert(0, 'Users')

    selected = st.sidebar.selectbox("Select User", user_list)

    st.sidebar.markdown(
        f"""
        ---
        👤 **Selected:** `{selected}`
        """
    )

 
    num_message, words, media, links = back.fetch_stats(selected, data)

    st.markdown("## 📌 Chat Overview")
    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric("💬 Messages", num_message)
    with c2:
        st.metric("📝 Words", words)
    with c3:
        st.metric("📸 Media", media)
    with c4:
        st.metric("🔗 Links", links)

    st.markdown("---")

    st.markdown("## 📅 Monthly Timeline")
    timeline = back.time_line(selected, data)

    fig, ax = plt.subplots()
    ax.plot(
        timeline['month_time'],
        timeline['message'],
        color="#1f77b4",
        marker="o"
    )
    ax.set_xlabel("Month")
    ax.set_ylabel("Messages")
    plt.xticks(rotation=45)
    st.pyplot(fig)
    plt.close(fig)


    st.markdown("## 🗓️ Daily Timeline (First 10 Days)")
    daily = back.daily_timeline(selected, data)

    fig, ax = plt.subplots()
    ax.plot(
        daily['daily_time'],
        daily['message'],
        color="#ff7f0e",
        marker="o"
    )
    ax.set_xlabel("Date")
    ax.set_ylabel("Messages")
    plt.xticks(rotation=45)
    st.pyplot(fig)
    plt.close(fig)

    st.markdown("---")

    
    st.markdown("## 📊 Activity Patterns")
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Busy Weekdays")
        busy_day = back.weekly_report(selected, data)
        fig, ax = plt.subplots()
        ax.bar(
            busy_day.index,
            busy_day.values,
            color="#2ca02c"
        )
        st.pyplot(fig)
        plt.close(fig)

    with col2:
        st.subheader("Busy Months")
        busy_month = back.monthly_report(selected, data)
        fig, ax = plt.subplots()
        ax.bar(
            busy_month.index,
            busy_month.values,
            color="#d62728"
        )
        st.pyplot(fig)
        plt.close(fig)

    st.markdown("---")

    if selected == 'Users':
        st.markdown("## 👥 Most Busy Users")
        x, pie = back.most_busy_users(data)

        col1, col2 = st.columns(2)
        with col1:
            fig, ax = plt.subplots()
            ax.bar(
                x.index,
                x.values,
                color="#9467bd"
            )
            plt.xticks(rotation=45)
            st.pyplot(fig)
            plt.close(fig)

        with col2:
            st.dataframe(pie)

    st.markdown("---")

    st.markdown("## ☁️ Word Cloud")
    wc = back.create_wordcloud(selected, data)
    if wc:
        fig, ax = plt.subplots()
        ax.imshow(wc)
        ax.axis("off")
        st.pyplot(fig)
        plt.close(fig)

    
    st.markdown("## 🗣️ Most Common Words")
    common = back.most_common_words(selected, data)

    fig, ax = plt.subplots()
    ax.bar(
        common[0],
        common[1],
        color="#8c564b"
    )
    plt.xticks(rotation=45)
    st.pyplot(fig)
    plt.close(fig)

    st.markdown("---")

    
    st.markdown("## 😄 Most Used Emojis")
    emoji_data = back.emoji_helper(selected, data)

    if not emoji_data.empty:
        col1, col2 = st.columns(2)

        with col1:
            st.dataframe(emoji_data)

        with col2:
            fig, ax = plt.subplots()
            ax.pie(
                emoji_data[1],
                labels=emoji_data[0],
                autopct="%0.1f%%",
                colors=plt.cm.Pastel1.colors
            )
            st.pyplot(fig)
            plt.close(fig)

st.markdown(
    """
    <hr>
    <p style="text-align:center; color:gray;">
        Built with ❤️ using Streamlit | WhatsApp Chat Analyzer
    </p>
    """,
    unsafe_allow_html=True
)
