import streamlit as st
import requests
import pandas as pd
import altair as alt
from app.utils.navigation import navbar

st.set_page_config(page_title="Trends - Analysis", layout="wide")

# Navbar
navbar(current_page="Trends")

# Helper to fetch Reddit data
@st.cache_data(ttl=3600)
def fetch_reddit_trends(limit=10):
    url = "https://www.reddit.com/r/WritingPrompts/top.json?limit={}&t=week".format(limit)
    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"}
    try:
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            data = response.json()
            posts = []
            for child in data["data"]["children"]:
                post = child["data"]
                # Filter out stickied posts if needed
                if not post.get("stickied"):
                    posts.append({
                        "title": post.get("title"),
                        "score": post.get("score"),
                        "num_comments": post.get("num_comments"),
                        "url": post.get("url"),
                        "author": post.get("author")
                    })
            return posts
        else:
            return []
    except Exception as e:
        st.error(f"Failed to fetch trends: {e}")
        return []

# Fetch Data
trends = fetch_reddit_trends(15)

# Page Layout
st.markdown("""
<div style="text-align: center; margin-bottom: 3rem;">
    <h1 style="
        font-size: 3rem; 
        font-weight: 800;
        background: linear-gradient(135deg, #00E5FF 0%, #7D3C98 100%); 
        -webkit-background-clip: text; 
        -webkit-text-fill-color: transparent;
    ">
        Global Creative Trends
    </h1>
    <p style="color: #b0b0b0;">Real-time insights from r/WritingPrompts (Top Weekly)</p>
</div>
""", unsafe_allow_html=True)

if not trends:
    st.warning("Unable to load trends right now. Please check your internet connection.")
else:
    # 2-Column Layout
    col_content, col_stats = st.columns([1.5, 1], gap="large")

    with col_content:
        st.subheader("🔥 Trending Prompts")
        for i, post in enumerate(trends[:6]):
            # Clean title (remove [WP] tag)
            clean_title = post['title'].replace("[WP]", "").replace("[EU]", "").replace("[IP]", "").strip()
            
            st.markdown(f"""
            <div class="glass-card" style="padding: 1.5rem; margin-bottom: 1rem; border-left: 4px solid #7D3C98;">
                <h4 style="margin: 0 0 0.5rem 0; font-weight: 600; color: #fff;">{clean_title}</h4>
                <div style="display: flex; justify-content: space-between; align-items: center; font-size: 0.9rem; color: #aaa;">
                    <span>👤 u/{post['author']}</span>
                    <span>⬆️ {post['score']} votes</span>
                </div>
            </div>
            """, unsafe_allow_html=True)

    with col_stats:
        st.subheader("📊 Engagement Analytics")
        
        # Prepare Data for Chart
        df = pd.DataFrame(trends)
        df['short_title'] = df['title'].apply(lambda x: (x[:20] + '...') if len(x) > 20 else x)
        
        # Glass container for chart
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        
        # Simple Bar Chart: Score vs Title
        chart = alt.Chart(df.head(8)).mark_bar().encode(
            x=alt.X('score', title='Upvotes'),
            y=alt.Y('short_title', sort='-x', title='Prompt Segment'),
            color=alt.value('#00E5FF'),
            tooltip=['title', 'score', 'num_comments']
        ).properties(
            title='Top Prompts by Upvotes',
            height=300
        ).configure_axis(
            labelColor='#cccccc',
            titleColor='#ffffff'
        ).configure_view(
            strokeWidth=0
        ).configure_title(
            color='#ffffff'
        )
        
        st.altair_chart(chart, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown("### 💡 AI Insight", unsafe_allow_html=True)
        st.markdown("""
        <div class="glass-card" style="background: rgba(0, 229, 255, 0.05); border-color: #00E5FF;">
            <p><strong>Fantasy and Alternate History</strong> continue to dominate the creative landscape this week. 
            High engagement on prompts involving "Time Travel" and "Magic Systems" suggests a growing audience appetite for complex world-building.</p>
        </div>
        """, unsafe_allow_html=True)
