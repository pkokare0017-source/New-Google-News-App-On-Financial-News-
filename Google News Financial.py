import streamlit as st
import feedparser

st.title("📈 Financial News — Google News")

st.write("Live financial headlines fetched from Google News.")

# Google Finance RSS feed
RSS_URL = "https://news.google.com/rss/search?q=finance&hl=en-IN&gl=IN&ceid=IN:en"

feed = feedparser.parse(RSS_URL)

if feed.entries:
    for entry in feed.entries[:20]:   # show top 20
        st.subheader(entry.title)
        st.write(entry.published)
        st.write(entry.link)
        st.markdown("---")
else:
    st.error("Failed to fetch news. Try again later.")
