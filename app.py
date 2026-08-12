import streamlit as st
import random 
import requests


st.set_page_config(page_title="AI Image Studio", page_icon="🎨")

st.title("🎨 AI Image Studio")

# Sidebar Settings
st.sidebar.header("Settings")

art_style = st.sidebar.selectbox(
    "Choose Art Style",
    ["Realistic", "Anime", "Cyberpunk", "Oil Painting", "3D Render", "Watercolor"]
)

width = st.sidebar.slider("Width", 256, 1024, 512, 64)
height = st.sidebar.slider("Height", 256, 1024, 512, 64)

# Magic Enhance checkbox (Task 3)
magic_enhance = st.sidebar.checkbox("✨ Enable Magic Enhance")

# Main area
prompt = st.text_input("Enter your image prompt", placeholder="A cat sitting on a throne...")

col1, col2 = st.columns(2)

with col1:
    generate = st.button("🎨 Generate Image", use_container_width=True)

with col2:
    surprise = st.button("🎲 Surprise Me!", use_container_width=True)

# Surprise Me prompts (Task 4)
surprise_prompts = [
    "An astronaut riding a horse on Mars",
    "A cyberpunk street food vendor in Tokyo at night",
    "A magical library floating in the clouds",
    "A robot chef cooking in a futuristic kitchen",
    "A dragon made of cherry blossoms flying over a Japanese temple"
]

# Decide the final prompt
if surprise:
    final_prompt = random.choice(surprise_prompts)
    st.info(f"Surprise Prompt: {final_prompt}")
elif generate and prompt:
    final_prompt = prompt
else:
    final_prompt = None

# Generate the image
if final_prompt:
    # Add art style
    full_prompt = f"{final_prompt}, {art_style} style"

    # Magic Enhance (Task 3)
    if magic_enhance:
        full_prompt += ", masterpiece, 8k resolution, highly detailed, trending on artstation, unreal engine 5 render"
       # Create the URL with width and height (Task 1 - Fix)
    url = f"https://image.pollinations.ai/prompt/{full_prompt}?width={width}&height={height}"

    st.image(url, caption=full_prompt, use_container_width=True)

    # Fetch the actual image bytes before the download button
    response = requests.get(url)
    image_bytes = response.content

    st.download_button(
        label="Download Image",
        data=image_bytes,
        file_name=f"{art_style}_image.png",
        mime="image/png"
    )