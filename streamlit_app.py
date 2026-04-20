import streamlit as st
import random
from datetime import datetime
import pandas as pd

# Page config
st.set_page_config(
    page_title="💑 Relationship Optimizer",
    page_icon="💕",
    layout="centered"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        text-align: center;
        padding: 1rem;
    }
    .action-card {
        background-color: #ffe6f0;
        padding: 1.5rem;
        border-radius: 20px;
        margin: 1rem 0;
        border-left: 5px solid #ff4b4b;
    }
    .constraint-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 15px;
        margin: 0.5rem 0;
        cursor: pointer;
        transition: transform 0.2s;
    }
    .constraint-card:hover {
        transform: scale(1.02);
        background-color: #e0e2e6;
    }
    .metric-box {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1rem;
        border-radius: 15px;
        color: white;
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)

# Title section
st.markdown('<div class="main-header">', unsafe_allow_html=True)
st.title("💑 Relationship Optimizer")
st.caption("Powered by Theory of Constraints + ❤️")
st.markdown('</div>', unsafe_allow_html=True)

# Initialize session state for tracking history
if 'history' not in st.session_state:
    st.session_state.history = []
if 'current_constraint' not in st.session_state:
    st.session_state.current_constraint = None

# Define constraints and actions
constraints_data = {
    "quality_time": {
        "icon": "⏰",
        "title": "Not enough quality time",
        "exploit_actions": [
            "📵 Put phones away for 30 minutes — just talk and listen",
            "🍳 Cook one meal together tonight (no distractions)",
            "🎲 Play a quick board game or card game right now",
            "🚶 Take a 20-minute walk together, hold hands"
        ],
        "subordinate_actions": [
            "❌ Stop checking work emails during couple time",
            "🚫 No TV or screens during dinner this week",
            "⏸️ Pause that game/project and be fully present"
        ],
        "elevate_actions": [
            "🗓️ Schedule a weekly 'no-distractions date night'",
            "✈️ Plan a weekend getaway for next month",
            "🎭 Find a recurring activity you both love (dance, climbing, cooking class)"
        ]
    },
    "communication": {
        "icon": "💬",
        "title": "Communication feels off",
        "exploit_actions": [
            "💝 Send a voice note with 3 things you appreciate about her",
            "❓ Ask 'How can I support you better this week?' and listen",
            "📝 Write a small love note and hide it where she'll find it",
            "🎙️ Have a 10-min check-in: Wins, struggles, needs"
        ],
        "subordinate_actions": [
            "📱 No one-word replies today — be intentional",
            "🛑 Don't interrupt when she's speaking",
            "👀 Put down the phone when she talks to you"
        ],
        "elevate_actions": [
            "📖 Start a shared 'couple questions' journal",
            "⏰ Set a daily 5-min check-in ritual",
            "🎯 Learn each other's love language (take the quiz together)"
        ]
    },
    "chores": {
        "icon": "🧹",
        "title": "Chores & responsibilities imbalance",
        "exploit_actions": [
            "✨ Do one chore she hates (without being asked!)",
            "🎵 Turn chore time into dance party + cleaning sprint (10 min)",
            "🍽️ Do ALL dishes tonight, tell her to relax"
        ],
        "subordinate_actions": [
            "🗣️ Stop saying 'I'll do it later' — do it now",
            "📋 Don't complain about chores — just do one quietly"
        ],
        "elevate_actions": [
            "📊 Create a shared Trello/Notion chore board",
            "💰 Hire a cleaner once a month together",
            "🔄 Rotate chores weekly so it feels fair"
        ]
    },
    "surprises": {
        "icon": "🎁",
        "title": "Missing spontaneity & surprises",
        "exploit_actions": [
            "🌸 Order flowers or her favorite snack to be delivered now",
            "🎬 Plan a surprise movie night (pick her favorite film + snacks)",
            "✍️ Write a poem or silly rhyme about something cute she did"
        ],
        "subordinate_actions": [
            "📆 Stop planning everything — leave room for spontaneity",
            "🔁 Don't fall into the same date routine every week"
        ],
        "elevate_actions": [
            "📦 Create a 'surprise box' with small gifts/notes to give randomly",
            "🎟️ Buy tickets to a future event as a surprise",
            "📱 Set random calendar reminders to do something unexpected"
        ]
    },
    "affection": {
        "icon": "🤗",
        "title": "Need more physical/non-physical affection",
        "exploit_actions": [
            "🤗 Give a long hug (20+ seconds) — it releases oxytocin!",
            "💆 Offer an unasked shoulder/back rub while watching TV",
            "💋 Random forehead or hand kiss when passing by"
        ],
        "subordinate_actions": [
            "📱 Don't let screens replace small touches",
            "😴 Stop going to sleep without saying 'I love you'"
        ],
        "elevate_actions": [
            "🧘 Start a '5-min morning cuddle' routine",
            "📝 Leave sticky notes with compliments around the house"
        ]
    }
}

# Sidebar with relationship stats
with st.sidebar:
    st.markdown("## 📊 Relationship Dashboard")
    st.markdown("---")
    
    # Show history count
    if len(st.session_state.history) > 0:
        st.metric("Actions Taken", len(st.session_state.history))
        st.markdown("**Recent constraints worked on:**")
        for h in st.session_state.history[-3:]:
            st.caption(f"• {h['constraint']} ({h['date']})")
    else:
        st.info("✨ No actions taken yet — pick a constraint below!")
    
    st.markdown("---")
    st.caption("💡 **How TOC works:**")
    st.caption("1. Find the ONE biggest bottleneck")
    st.caption("2. Exploit it (quick fix)")
    st.caption("3. Subordinate everything else")
    st.caption("4. Elevate (long-term solution)")
    st.caption("5. Repeat → Find new constraint")

# Main area
st.markdown("### 🎯 Step 1: Identify the current constraint")
st.markdown("*What feels like the biggest blocker in your relationship right now?*")

# Display constraints as clickable cards
cols = st.columns(2)
for idx, (key, data) in enumerate(constraints_data.items()):
    col = cols[idx % 2]
    with col:
        with st.container():
            st.markdown(f"""
            <div class="constraint-card" onclick="console.log('clicked')">
                <h3>{data['icon']} {data['title']}</h3>
            </div>
            """, unsafe_allow_html=True)
            if st.button(f"Select {data['icon']}", key=f"btn_{key}"):
                st.session_state.current_constraint = key
                st.rerun()

# Show selected constraint and actions
if st.session_state.current_constraint:
    constraint = constraints_data[st.session_state.current_constraint]
    
    st.markdown("---")
    st.markdown(f"## {constraint['icon']} Working on: {constraint['title']}")
    
    # Create tabs for TOC steps
    tab1, tab2, tab3 = st.tabs(["🎯 Exploit (Quick win)", "⛔ Subordinate (Stop doing)", "🚀 Elevate (Long-term)"])
    
    with tab1:
        st.markdown("#### 🔥 Do this NOW")
        exploit_action = st.selectbox(
            "Choose an action to exploit the constraint:",
            constraint['exploit_actions'],
            key="exploit_select"
        )
        if st.button("✅ Take this action!", type="primary", use_container_width=True):
            st.balloons()
            st.success(f"🎉 Amazing! {exploit_action}")
            # Save to history
            st.session_state.history.append({
                'date': datetime.now().strftime("%Y-%m-%d %H:%M"),
                'constraint': constraint['title'],
                'action': exploit_action,
                'type': 'exploit'
            })
            st.audio("https://www.soundjay.com/misc/sounds/bell-ringing-05.mp3", format="audio/mp3", autoplay=True)
    
    with tab2:
        st.markdown("#### 🛑 Stop doing these things")
        for action in constraint['subordinate_actions']:
            st.checkbox(f"🚫 {action}", key=f"sub_{action[:20]}")
        
        if st.button("Commit to stopping", use_container_width=True):
            st.info("💪 Small changes add up! You've got this.")
    
    with tab3:
        st.markdown("#### 🌱 Build lasting change")
        elevate_action = st.selectbox(
            "Long-term solution to implement:",
            constraint['elevate_actions'],
            key="elevate_select"
        )
        if st.button("📅 Commit to this", use_container_width=True):
            st.success(f"🌟 Great choice! Schedule this: {elevate_action}")
            st.session_state.history.append({
                'date': datetime.now().strftime("%Y-%m-%d %H:%M"),
                'constraint': constraint['title'],
                'action': elevate_action,
                'type': 'elevate'
            })
    
    # Reset button
    if st.button("🔄 Find new constraint", use_container_width=True):
        st.session_state.current_constraint = None
        st.rerun()

else:
    st.info("👆 Select a constraint above to get personalized actions!")

# Footer
st.markdown("---")
st.caption("💖 Remember: Focus on ONE constraint at a time. When it's no longer a bottleneck, come back and find the next one!")