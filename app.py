
import streamlit as st
import streamlit.components.v1 as components
import json

st.set_page_config(
    page_title="RYAN VISUAL GENERATOR",
    page_icon="🎨",
    layout="wide"
)

EXTENSION_ID = "iinoknkfoimlclbacohnpggbpnpjdogc"

st.title("🎨 RYAN VISUAL GENERATOR")
st.caption("Bulk AI Visual Studio — Google Flow")

st.divider()

profile = st.radio(
    "SELECT YOUR CHANNEL",
    ["RYAN FINANCE", "RYAN PSYCHOLOGY"],
    horizontal=True
)

st.divider()

attach_tab, write_tab, settings_tab = st.tabs(
    ["📎 ATTACH", "✍️ WRITE", "⚙️ SETTINGS"]
)

with attach_tab:
    st.subheader("Character Reference")

    st.write(f"Character reference for {profile}")

    character_image = st.file_uploader(
        "Upload one character reference image",
        type=["png", "jpg", "jpeg"],
        key=profile
    )

    if character_image:
        st.image(character_image, width=220)

with write_tab:
    st.subheader("Visual Prompts")

    prompt_file = st.file_uploader(
        "Upload TXT prompt file",
        type=["txt"]
    )

    default_prompts = ""

    if prompt_file:
        default_prompts = prompt_file.getvalue().decode(
            "utf-8-sig",
            errors="replace"
        )

    prompts_text = st.text_area(
        "Paste all your visual prompts below",
        value=default_prompts,
        height=350,
        placeholder="Prompt 1...\n\nPrompt 2...\n\nPrompt 3..."
    )

    prompts = [
        p.strip()
        for p in prompts_text.split("\n\n")
        if p.strip()
    ]

    st.metric("TOTAL PROMPTS", len(prompts))

    st.caption("One paragraph separated by a blank line = one prompt.")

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

st.divider()

st.subheader("GOOGLE FLOW CONNECTION")

if not prompts:
    st.info("Add your visual prompts before starting.")
else:
    queue_data = {
        "app": "RYAN VISUAL GENERATOR",
        "queue_version": "1.0",
        "profile": profile,
        "settings": {
            "model": model,
            "aspect_ratio": aspect_ratio,
            "quality": quality,
            "images_per_prompt": images_per_prompt,
            "speed": speed
        },
        "total_prompts": len(prompts),
        "prompts": [
            {
                "number": index + 1,
                "text": prompt
            }
            for index, prompt in enumerate(prompts)
        ]
    }

    queue_json = json.dumps(
        queue_data,
        ensure_ascii=False
    ).replace("<", "\\u003c")

    extension_id_json = json.dumps(EXTENSION_ID)

    html_code = """
    <div style="font-family:Arial,sans-serif;padding:8px;">
      <button id="connect"
        style="background:#2563eb;color:white;border:0;
        padding:13px 20px;border-radius:8px;width:100%;
        font-size:15px;font-weight:bold;cursor:pointer;">
        CONNECT & START GENERATION
      </button>
      <p id="status" style="font-size:14px;">
        Ready to connect with RYAN FLOW AUTOMATOR.
      </p>
    </div>

    <script>
      const extensionId = EXTENSION_ID_PLACEHOLDER;
      const queue = QUEUE_PLACEHOLDER;

      document.getElementById("connect").addEventListener(
        "click", function () {
          const status = document.getElementById("status");
          status.textContent = "Connecting to extension...";

          if (!window.chrome || !chrome.runtime ||
              !chrome.runtime.sendMessage) {
            status.textContent =
              "Extension connection API is unavailable in this page.";
            return;
          }

          chrome.runtime.sendMessage(
            extensionId,
            {
              type: "RYAN_QUEUE_START",
              queue: queue
            },
            function (response) {
              if (chrome.runtime.lastError) {
                status.textContent =
                  "Connection failed: " +
                  chrome.runtime.lastError.message;
                return;
              }

              if (response && response.success) {
                status.textContent =
                  "Queue successfully sent! Total prompts: " +
                  response.total +
                  ". Automatic image generation is not started yet.";
              } else {
                status.textContent =
                  response?.message || "Queue transfer failed.";
              }
            }
          );
        }
      );
    </script>
    """

    html_code = html_code.replace(
        "EXTENSION_ID_PLACEHOLDER",
        extension_id_json
    ).replace(
        "QUEUE_PLACEHOLDER",
        queue_json
    )

    components.html(
        html_code,
        height=130,
        scrolling=False
    )

st.info(
    "This stage tests website-to-extension queue transfer. "
    "Google Flow generation and automatic image downloads "
    "will be developed and tested separately."
)

st.caption("RYAN VISUAL GENERATOR | Connection Test Version")
