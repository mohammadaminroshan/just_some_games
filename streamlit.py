import streamlit as st

# --- Page Configuration ---
st.set_page_config(
    page_title="A Little Moment for You",
    page_icon="💖",
    layout="centered"
)

# Define your custom image URL here
IMAGE_URL = "ourphoto.jpg" 

# --- 1. Lovely Header ---
st.title("✨ A Special Message Just For You, My Dearest Friend ✨")

# --- 2. Romantic Entry Greeting ---
st.markdown("""
    ***
    ## Hello, Dearest Soul!
    
    Welcome to this little corner of joy and reflection. I wanted to create a moment
    where you could feel appreciated and loved.
    
    ***
""")

# --- 3. Selection Area (Radio Buttons) ---

st.header("Are you ready for a little moment of loveliness?")

# Using Radio Button instead of Checkbox for better visibility
# We use a container to style it specifically in CSS
with st.container():
    choice = st.radio(
        "", # Label is hidden/empty as we used the header above
        ("Waiting for the right moment...", "✨ Yes, show me the surprise! ✨"),
        index=0,
        key="surprise_radio"
    )

# --- 4. Conditional Display ---

# Check if the "Yes" option is selected
if choice == "✨ Yes, show me the surprise! ✨":
    st.markdown("---")
    
    # Joyful header
    st.subheader("🎉 You said YES! Here is your moment of joy. 🎉")

    st.balloons()

    # Display the Image
    st.image(
        IMAGE_URL,
        caption="A beautiful image to reflect the warmth you bring to my life.",
        use_container_width=True 
    )

    st.markdown("---")
    
    # Heartfelt Note
    st.markdown("""
        ### A Heartfelt Note
        
        **To the one who makes the world brighter:**
        
        Every time I think of you, I'm reminded of the incredible kindness and light
        you carry. You deserve all the happiness in the universe. You are cherished, 
        valued, and loved more than words can say.
        
        Sending you the biggest, warmest hug right now!
        
        With endless admiration,
        Your Friend
    """)
    
    st.markdown("---")

    # The Thank You Message
    st.subheader("Thank you for being with me in all of my years.")

# --- Footer ---
st.markdown("---")
st.caption("This little app was made with all the love in the world.")

# --- CSS Styling ---
st.markdown(
    """
    <style>
        /* Root Colors */
        :root {
            --romantic-pink: #FF1493;
            --soft-pink: #FF69B4;
            --gold: #FFD700;
            --bg-dark: #1a0510;
        }
    
        /* 1. Romantic Background Gradient */
        .stApp {
            background: linear-gradient(135deg, #2e0219 0%, #0f0408 100%);
        }

        /* 2. Titles and Fonts */
        .stTitle {
            text-align: center;
            color: var(--soft-pink) !important; 
            font-family: 'Brush Script MT', cursive;
            font-size: 3rem !important;
            text-shadow: 2px 2px 4px #000;
        }

        h2 {
            text-align: center;
            color: var(--romantic-pink) !important;
            font-family: 'Comic Sans MS', cursive, sans-serif;
            text-shadow: 1px 1px 2px #000;
        }
        
        /* Header for the question */
        .stHeader h1, .stHeader {
            color: var(--gold) !important;
            text-align: center;
            font-family: 'Verdana', sans-serif;
            font-size: 1.8rem;
        }

        /* 3. RADIO BUTTON STYLING (The visible box) */
        /* This targets the container of the radio buttons */
        div[role="radiogroup"] {
            background-color: rgba(255, 255, 255, 0.95); /* Almost solid white for max visibility */
            padding: 20px;
            border-radius: 15px;
            border: 3px solid var(--gold); /* Gold border */
            box-shadow: 0px 0px 15px rgba(255, 105, 180, 0.5); /* Pink glow */
            margin: 0 auto; /* Center it */
            max-width: 500px;
        }

        /* The text inside the radio buttons */
        div[role="radiogroup"] label p {
            font-size: 1.3rem !important;
            font-weight: bold !important;
            color: #C71585 !important; /* Dark Pink text specifically for options */
        }
        
        /* 4. General Text Styling */
        .stMarkdown p {
             color: #FFE4E1 !important; /* Light text for the dark background parts */
             font-size: 1.1em;
             line-height: 1.6;
        }
        
        /* Bold text in notes */
        .stMarkdown strong {
            color: var(--gold) !important;
        }

        /* Subheaders (The thank you message) */
        h3 {
            color: #00FFFF !important; /* Cyan for high contrast */
            text-align: center;
        }
    </style>
    """,
    unsafe_allow_html=True
)