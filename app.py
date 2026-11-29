
import streamlit as st

st.set_page_config(
    page_title="RYAN VISUAL GENERATOR",
    page_icon="🎨",
    layout="wide"
)

st.title("🎨 RYAN VISUAL GENERATOR")
st.caption("Bulk AI Visual Studio — Google Flow")

st.divider()

# Profile selection
profile = st.radio(
    "SELECT YOUR CHANNEL",
    ["RYAN FINANCE", "RYAN PSYCHOLOGY"],
    horizontal=True
)

st.divider()

# Main sections
attach_tab, write_tab, settings_tab = st.tabs(
    ["📎 ATTACH", "✍️ WRITE", "⚙️ SETTINGS"]
)

with attach_tab:
    st.subheader("Character Reference")

    st.write(f"Upload the permanent character reference for {profile}.")

    character_image = st.file_uploader(
        "Upload one character reference image",
        type=["png", "jpg", "jpeg"],
        key=profile
    )

    if character_image:
        st.image(character_image, width=220)

    st.info(
        "Each channel will have its own permanent character reference. "
        "Persistent saving will be added in a later development step."
    )

with write_tab:
    st.subheader("Visual Prompts")

    prompt_file = st.file_uploader(
        "Upload TXT prompt file",
        type=["txt"]
    )

    default_prompts = ""

    if prompt_file:
        default_prompts = prompt_file.getvalue().decode(
            "utf-8-sig", errors="replace"
        )

    prompts_text = st.text_area(
        "Paste all your visual prompts below",
        value=default_prompts,
        height=350,
        placeholder="Paste prompt 1...\n\nPaste prompt 2...\n\nPaste prompt 3..."
    )

    prompts = [
        p.strip()
        for p in prompts_text.split("\n\n")
        if p.strip()
    ]

    st.metric("TOTAL PROMPTS", len(prompts))

    st.caption(
        "One paragraph separated by a blank line = one image prompt."
    )

with settings_tab:
    st.subheader("Generation Settings")

    model = st.selectbox(
        "AI Model",
        ["Nano Banana Pro", "Nano Banana 2.1", "Nano Banana Lite"]
    )

    aspect_ratio = st.selectbox(
        "Aspect Ratio",
        ["16:9", "9:16", "1:1", "4:3", "3:4", "4:9"]
    )

    quality = st.selectbox(
        "Image Quality",
        ["Standard", "2K Upscale", "4K Upscale"]
    )

    images_per_prompt = st.selectbox(
        "Images Per Prompt",
        [1, 2, 3, 4]
    )

    speed = st.selectbox(
        "Generation Speed",
        ["Slow", "Balanced", "Fast", "Custom"]
    )

st.divider()

st.subheader("GENERATION DASHBOARD")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Prompts", len(prompts))

with col2:
    st.metric("Completed", 0)

with col3:
    st.metric("Remaining", len(prompts))

if st.button("📋 PREPARE QUEUE", use_container_width=True):
    if not prompts:
        st.warning("Please add at least one prompt first.")
    else:
        st.success(
            f"{len(prompts)} prompts loaded successfully. "
            "Queue preparation is ready."
        )

st.info(
    "Google Flow connection and automatic image generation "
    "will be integrated and tested in the next development stages."
)

st.caption("RYAN VISUAL GENERATOR | Initial Development Version")
