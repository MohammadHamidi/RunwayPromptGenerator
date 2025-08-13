# Enhanced Runway Prompt Builder
# Significantly improved UI/UX with modern design, better workflow, and enhanced functionality

import textwrap
import json
import datetime as dt
import streamlit as st
from streamlit_option_menu import option_menu
import streamlit.components.v1 as components

# Enhanced page config with custom CSS
st.set_page_config(
    page_title="🎬 Runway Prompt Builder Pro",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for enhanced styling
st.markdown("""
<style>
    /* Main theme colors */
    :root {
        --primary-color: #6366f1;
        --secondary-color: #8b5cf6;
        --accent-color: #f59e0b;
        --success-color: #10b981;
        --warning-color: #f59e0b;
        --danger-color: #ef4444;
        --bg-gradient: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    
    /* Enhanced header styling */
    .main-header {
        background: var(--bg-gradient);
        padding: 2rem;
        border-radius: 15px;
        margin-bottom: 2rem;
        text-align: center;
        color: white;
        box-shadow: 0 8px 32px rgba(0,0,0,0.1);
    }
    
    .main-header h1 {
        margin: 0;
        font-size: 2.5rem;
        font-weight: 700;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
    }
    
    .main-header p {
        margin: 0.5rem 0 0 0;
        opacity: 0.9;
        font-size: 1.1rem;
    }
    
    /* Enhanced card styling */
    .stExpander {
        border: 1px solid #e5e7eb;
        border-radius: 12px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.05);
        margin-bottom: 1rem;
        overflow: hidden;
    }
    
    .stExpander > div:first-child {
        background: linear-gradient(90deg, #f8fafc 0%, #f1f5f9 100%);
        border-bottom: 1px solid #e5e7eb;
    }
    
    /* Progress indicator */
    .progress-container {
        background: white;
        padding: 1rem;
        border-radius: 10px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.05);
        margin-bottom: 1.5rem;
    }
    
    .progress-step {
        display: inline-block;
        padding: 0.5rem 1rem;
        margin: 0.25rem;
        border-radius: 20px;
        font-weight: 600;
        font-size: 0.9rem;
    }
    
    .progress-step.active {
        background: var(--primary-color);
        color: white;
    }
    
    .progress-step.completed {
        background: var(--success-color);
        color: white;
    }
    
    .progress-step.pending {
        background: #f3f4f6;
        color: #6b7280;
    }
    
    /* Enhanced buttons */
    .stButton > button {
        border-radius: 8px;
        font-weight: 600;
        transition: all 0.3s ease;
        border: none;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(0,0,0,0.15);
    }
    
    /* Preset cards */
    .preset-card {
        background: white;
        border: 2px solid #e5e7eb;
        border-radius: 12px;
        padding: 1rem;
        margin: 0.5rem 0;
        cursor: pointer;
        transition: all 0.3s ease;
    }
    
    .preset-card:hover {
        border-color: var(--primary-color);
        box-shadow: 0 4px 16px rgba(99, 102, 241, 0.1);
        transform: translateY(-2px);
    }
    
    .preset-card.selected {
        border-color: var(--primary-color);
        background: linear-gradient(135deg, #f0f0ff 0%, #f8f9ff 100%);
    }
    
    /* Shot list styling */
    .shot-item {
        background: white;
        border: 1px solid #e5e7eb;
        border-radius: 8px;
        padding: 1rem;
        margin: 0.5rem 0;
        transition: all 0.3s ease;
    }
    
    .shot-item:hover {
        box-shadow: 0 4px 12px rgba(0,0,0,0.1);
    }
    
    /* Live preview styling */
    .preview-container {
        background: linear-gradient(135deg, #1f2937 0%, #374151 100%);
        border-radius: 12px;
        padding: 1.5rem;
        color: white;
        margin: 1rem 0;
    }
    
    .preview-container code {
        background: rgba(0,0,0,0.3);
        padding: 1rem;
        border-radius: 8px;
        color: #e5e7eb;
    }
    
    /* Metrics styling */
    .metric-card {
        background: white;
        padding: 1rem;
        border-radius: 8px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.05);
        text-align: center;
        border-left: 4px solid var(--primary-color);
    }
    
    /* Sidebar enhancements */
    .css-1d391kg {
        background: linear-gradient(180deg, #f8fafc 0%, #f1f5f9 100%);
    }
    
    /* Form field enhancements */
    .stTextInput > div > div > input,
    .stTextArea > div > div > textarea,
    .stSelectbox > div > div > select {
        border-radius: 8px;
        border: 2px solid #e5e7eb;
        transition: border-color 0.3s ease;
    }
    
    .stTextInput > div > div > input:focus,
    .stTextArea > div > div > textarea:focus,
    .stSelectbox > div > div > select:focus {
        border-color: var(--primary-color);
        box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.1);
    }
    
    /* Success/Error messages */
    .success-message {
        background: linear-gradient(90deg, #d1fae5 0%, #a7f3d0 100%);
        border: 1px solid #10b981;
        border-radius: 8px;
        padding: 1rem;
        margin: 1rem 0;
        color: #065f46;
    }
    
    .warning-message {
        background: linear-gradient(90deg, #fef3c7 0%, #fde68a 100%);
        border: 1px solid #f59e0b;
        border-radius: 8px;
        padding: 1rem;
        margin: 1rem 0;
        color: #92400e;
    }
    
    /* Tooltip styling */
    .tooltip {
        position: relative;
        display: inline-block;
        cursor: help;
    }
    
    .tooltip .tooltiptext {
        visibility: hidden;
        width: 200px;
        background-color: #374151;
        color: white;
        text-align: center;
        border-radius: 6px;
        padding: 8px;
        position: absolute;
        z-index: 1;
        bottom: 125%;
        left: 50%;
        margin-left: -100px;
        opacity: 0;
        transition: opacity 0.3s;
        font-size: 0.8rem;
    }
    
    .tooltip:hover .tooltiptext {
        visibility: visible;
        opacity: 1;
    }
    
    /* Animation classes */
    .fade-in {
        animation: fadeIn 0.5s ease-in;
    }
    
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(10px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    .slide-in {
        animation: slideIn 0.3s ease-out;
    }
    
    @keyframes slideIn {
        from { transform: translateX(-20px); opacity: 0; }
        to { transform: translateX(0); opacity: 1; }
    }
</style>
""", unsafe_allow_html=True)

# --------------- Enhanced Utilities ---------------

def create_tooltip(text, tooltip_text):
    return f"""
    <div class="tooltip">{text}
        <span class="tooltiptext">{tooltip_text}</span>
    </div>
    """

def display_progress_steps(current_step=1):
    steps = [
        "Scene & Subject",
        "Camera Setup", 
        "Aesthetics",
        "Review & Export"
    ]
    
    progress_html = '<div class="progress-container"><div style="text-align: center;">'
    
    for i, step in enumerate(steps, 1):
        if i < current_step:
            class_name = "completed"
        elif i == current_step:
            class_name = "active"
        else:
            class_name = "pending"
        
        progress_html += f'<span class="progress-step {class_name}">Step {i}: {step}</span>'
    
    progress_html += '</div></div>'
    return progress_html

def join_nonempty(parts, sep=" "):
    return sep.join([p.strip() for p in parts if p and str(p).strip()])

def make_camera_line(cam_style, cam_framing):
    bits = []
    if cam_style: bits.append(cam_style)
    if cam_framing: bits.append(cam_framing)
    return ", ".join(bits)

def assemble_prompt(
    scene, subject, action, extras,
    cam_style, cam_framing, cam_movement, lens,
    style_tags, lighting, color_grade, vfx,
    aspect_hint, duration, model, guidance, aesthetic_strength
):
    lines = []

    camera_line = make_camera_line(cam_style, cam_framing)
    if camera_line or cam_movement:
        cam_bits = []
        if camera_line: cam_bits.append(camera_line)
        if cam_movement: cam_bits.append(cam_movement)
        lines.append("Camera: " + "; ".join(cam_bits))

    ssa_parts = []
    if subject: ssa_parts.append(subject)
    if action: ssa_parts.append(action)
    subject_action = join_nonempty(ssa_parts, sep="; ")

    scene_block = join_nonempty([scene, subject_action, extras], sep=" — ")
    if scene_block:
        lines.append(scene_block)

    look = []
    if style_tags: look.append(style_tags)
    if lighting:   look.append(lighting)
    if color_grade: look.append(f"color grade: {color_grade}")
    if lens: look.append(f"lens: {lens}")
    if vfx: look.append(vfx)
    if look:
        lines.append("; ".join(look))

    if aspect_hint:
        lines.append(f"aspect: {aspect_hint}")

    if guidance:
        lines.append(guidance)

    if "Video" in model and duration:
        lines.append(f"duration: {duration}s")

    lines.append(f"aesthetic strength: {aesthetic_strength}/100")

    return " ".join(lines)

def validate_prompt_fields(scene, subject, action):
    errors = []
    warnings = []
    
    if not scene.strip():
        errors.append("Scene setting is required")
    
    if not subject.strip():
        warnings.append("Consider adding a primary subject for better results")
    
    if not action.strip() and "Video" in st.session_state.get('model', ''):
        warnings.append("Action description recommended for video generation")
    
    return errors, warnings

def export_payload(model, prompt, meta):
    return {
        "model": model,
        "prompt": prompt,
        "meta": meta,
        "export_info": {
            "app_version": "2.0.0",
            "exported_at": dt.datetime.utcnow().isoformat() + "Z"
        }
    }

# --------------- Enhanced Preset Library ---------------
PRESETS = {
    "🎬 Cinematic Portrait": {
        "description": "Professional portrait with cinematic lighting and movement",
        "category": "Portrait",
        "difficulty": "Intermediate",
        "scene": "city rooftop at golden hour, gentle breeze",
        "subject": "a person in a tailored jacket",
        "action": "turns toward camera and smiles",
        "extras": "hair moves slightly; distant skyline bokeh",
        "cam_style": "tripod/static",
        "cam_framing": "medium close-up",
        "cam_movement": "slow dolly-in",
        "lens": "85mm, shallow depth of field",
        "style_tags": "cinematic, photorealistic",
        "lighting": "soft backlight with warm rim",
        "color_grade": "subtle teal-and-orange",
        "vfx": "gentle film grain",
        "aspect": "16:9",
        "aesthetic_strength": 55,
        "guidance": "subject centered; clean background; crisp focus"
    },
    "📦 Product Hero": {
        "description": "Clean product showcase with professional studio lighting",
        "category": "Commercial",
        "difficulty": "Beginner",
        "scene": "seamless studio tabletop",
        "subject": "a matte black wireless earbud case, lid open",
        "action": "case rotates 15° clockwise and settles",
        "extras": "soft shadow under product; subtle reflection on surface",
        "cam_style": "tripod/static",
        "cam_framing": "close-up",
        "cam_movement": "micro dolly-in",
        "lens": "50mm, macro adapter",
        "style_tags": "editorial, premium, sharp",
        "lighting": "soft top light with controlled rim",
        "color_grade": "neutral with rich blacks",
        "vfx": "none",
        "aspect": "4:3",
        "aesthetic_strength": 45,
        "guidance": "product centered; uncluttered frame"
    },
    "🌧️ Moody Landscape": {
        "description": "Atmospheric landscape with natural movement and lighting",
        "category": "Landscape",
        "difficulty": "Advanced",
        "scene": "misty forest clearing at dusk",
        "subject": "a mossy path leading into fog",
        "action": "fog drifts gently; leaves sway",
        "extras": "distant fireflies twinkle",
        "cam_style": "handheld",
        "cam_framing": "wide shot",
        "cam_movement": "slow pan left",
        "lens": "35mm",
        "style_tags": "photorealistic, atmospheric",
        "lighting": "low-key, soft volumetric light rays",
        "color_grade": "cool muted tones",
        "vfx": "subtle film grain",
        "aspect": "2.39:1",
        "aesthetic_strength": 65,
        "guidance": "steady motion; natural textures emphasized"
    },
    "🧪 Stylized Anime": {
        "description": "High-energy anime-inspired scene with dynamic movement",
        "category": "Stylized",
        "difficulty": "Advanced",
        "scene": "neon alley with puddles after rain",
        "subject": "a young hero with wind-blown scarf",
        "action": "runs toward camera; scarf trails dramatically",
        "extras": "signs flicker; puddle reflections shimmer",
        "cam_style": "FPV",
        "cam_framing": "medium shot",
        "cam_movement": "dynamic push-in",
        "lens": "slight wide angle",
        "style_tags": "anime-inspired, high-energy, stylized",
        "lighting": "neon cyan/magenta mix",
        "color_grade": "vibrant saturation",
        "vfx": "speed lines subtle, light bloom",
        "aspect": "16:9",
        "aesthetic_strength": 75,
        "guidance": "hero remains prominent; legible silhouette"
    },
    "🍔 Macro Food": {
        "description": "Appetizing close-up food photography with natural details",
        "category": "Food",
        "difficulty": "Intermediate",
        "scene": "rustic wooden tabletop",
        "subject": "a stacked burger with sesame bun",
        "action": "steam wafts upward; cheese softens",
        "extras": "sesame seeds sparkle; light crumbs on table",
        "cam_style": "tripod/static",
        "cam_framing": "macro close-up",
        "cam_movement": "gentle arc right",
        "lens": "100mm macro",
        "style_tags": "appetizing, crisp, commercial",
        "lighting": "soft key with warm fill",
        "color_grade": "rich, warm tones",
        "vfx": "subtle depth haze",
        "aspect": "1:1",
        "aesthetic_strength": 50,
        "guidance": "texture clarity; appetizing highlights"
    },
    "🏙 Architectural Exterior": {
        "description": "Clean architectural photography with natural movement",
        "category": "Architecture",
        "difficulty": "Intermediate",
        "scene": "modern glass tower, early morning",
        "subject": "facade reflecting clouds",
        "action": "clouds move; birds cross frame",
        "extras": "soft traffic motion below",
        "cam_style": "drone-like",
        "cam_framing": "wide shot",
        "cam_movement": "slow upward tilt",
        "lens": "24mm",
        "style_tags": "clean, minimalist, photoreal",
        "lighting": "soft cool skylight",
        "color_grade": "neutral, slightly desaturated",
        "vfx": "none",
        "aspect": "16:9",
        "aesthetic_strength": 60,
        "guidance": "straight lines; minimal distortion"
    },
}

# --------------- Session State Initialization ---------------
def init_session_state():
    defaults = {
        'shots': [],
        'seed_on': False,
        'current_step': 1,
        'selected_preset': None,
        'form_data': {
            'scene': '',
            'subject': '',
            'action': '',
            'extras': '',
            'cam_style': '',
            'cam_framing': '',
            'cam_movement': '',
            'lens': '',
            'style_tags': '',
            'lighting': '',
            'color_grade': '',
            'vfx': '',
            'aesthetic_strength': 60,
            'guidance': ''
        },
        'model': 'Gen-4 Video',
        'aspect': '16:9',
        'duration': 5
    }
    
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value

init_session_state()

# --------------- Enhanced Header ---------------
st.markdown("""
<div class="main-header">
    <h1>🎬 Runway Prompt Builder Pro</h1>
    <p>Create professional AI video and image prompts with enhanced workflow and presets</p>
</div>
""", unsafe_allow_html=True)

# --------------- Enhanced Sidebar ---------------
with st.sidebar:
    st.markdown("### ⚙️ Model & Settings")
    
    model = st.selectbox(
        "🎯 Target Model",
        ["Gen-4 Video", "Gen-4 Image", "Frames (Image)"],
        index=["Gen-4 Video", "Gen-4 Image", "Frames (Image)"].index(st.session_state.model),
        help="Choose your target Runway model. Video models work best with motion-focused prompts."
    )
    st.session_state.model = model
    
    st.markdown("---")
    
    # Aspect ratio with visual icons
    aspect_options = {
        "16:9": "📺 Landscape (16:9)",
        "9:16": "📱 Portrait (9:16)", 
        "1:1": "⬜ Square (1:1)",
        "4:3": "📷 Classic (4:3)",
        "3:2": "🖼️ Photo (3:2)",
        "2.39:1": "🎬 Cinematic (2.39:1)",
        "Custom": "⚙️ Custom"
    }
    
    aspect = st.selectbox(
        "📐 Aspect Ratio",
        list(aspect_options.keys()),
        format_func=lambda x: aspect_options[x],
        index=list(aspect_options.keys()).index(st.session_state.aspect),
        help="Aspect ratio affects composition and framing"
    )
    st.session_state.aspect = aspect
    
    custom_aspect = ""
    if aspect == "Custom":
        custom_aspect = st.text_input(
            "Custom Aspect",
            placeholder="e.g., 2048x1024 or 5:4",
            help="Enter custom dimensions or ratio"
        )
    
    # Duration for video models
    if "Video" in model:
        st.markdown("---")
        duration = st.select_slider(
            "⏱️ Target Duration",
            options=[5, 10],
            value=st.session_state.duration,
            help="Video duration in seconds. Start with 5s for faster iteration."
        )
        st.session_state.duration = duration
    
    st.markdown("---")
    
    # Seed settings
    seed_on = st.checkbox(
        "🎲 Use Fixed Seed",
        value=st.session_state.seed_on,
        help="Enable for consistent results across generations"
    )
    st.session_state.seed_on = seed_on
    
    seed_val = st.number_input(
        "Seed Value",
        min_value=0,
        value=1234,
        step=1,
        disabled=not seed_on,
        help="Random seed for reproducible results"
    )
    
    # Production notes
    st.markdown("---")
    notes = st.text_area(
        "📝 Production Notes",
        placeholder="Project notes, shot references, etc.",
        help="Internal notes (not included in prompt)"
    )

# --------------- Enhanced Preset Library Section ---------------
st.markdown("### 🎛️ Preset Library")

# Preset filter and search
col1, col2 = st.columns([2, 1])
with col1:
    preset_search = st.text_input(
        "🔍 Search Presets",
        placeholder="Search by name, category, or description...",
        help="Filter presets by keywords"
    )

with col2:
    category_filter = st.selectbox(
        "🏷️ Filter by Category",
        ["All"] + list(set(p.get("category", "Other") for p in PRESETS.values())),
        help="Filter by preset category"
    )

# Filter presets
filtered_presets = {}
for name, preset in PRESETS.items():
    # Apply search filter
    if preset_search:
        search_text = f"{name} {preset.get('description', '')} {preset.get('category', '')}".lower()
        if preset_search.lower() not in search_text:
            continue
    
    # Apply category filter
    if category_filter != "All" and preset.get("category") != category_filter:
        continue
    
    filtered_presets[name] = preset

# Display presets in cards
if filtered_presets:
    preset_cols = st.columns(2)
    for i, (name, preset) in enumerate(filtered_presets.items()):
        with preset_cols[i % 2]:
            # Create preset card
            card_class = "selected" if st.session_state.selected_preset == name else ""
            
            if st.button(
                f"{name}",
                key=f"preset_{i}",
                help=f"{preset.get('description', '')} | Difficulty: {preset.get('difficulty', 'Unknown')}",
                use_container_width=True
            ):
                # Apply preset to form data
                st.session_state.selected_preset = name
                for key, value in preset.items():
                    if key in st.session_state.form_data:
                        st.session_state.form_data[key] = value
                    elif key == 'aspect':
                        st.session_state.aspect = value
                
                st.success(f"✅ Applied preset: {name}")
                st.rerun()
            
            # Display preset info
            st.caption(f"🏷️ {preset.get('category', 'Other')} | 🎯 {preset.get('difficulty', 'Unknown')}")
            st.caption(preset.get('description', ''))
else:
    st.info("No presets match your search criteria.")

st.markdown("---")

# --------------- Progress Indicator ---------------
st.markdown(display_progress_steps(st.session_state.current_step), unsafe_allow_html=True)

# --------------- Enhanced Main Form ---------------
col_left, col_right = st.columns([3, 2])

with col_left:
    # Step 1: Scene & Subject
    with st.expander("1️⃣ Scene & Subject", expanded=True):
        scene = st.text_area(
            "🎬 Scene Setting",
            value=st.session_state.form_data['scene'],
            placeholder="e.g., neon alley after rain; misty forest at dusk; modern studio space",
            help="Describe the environment and setting. Be specific about time, weather, and atmosphere.",
            key="scene_input"
        )
        st.session_state.form_data['scene'] = scene
        
        subject = st.text_input(
            "👤 Primary Subject",
            value=st.session_state.form_data['subject'],
            placeholder="e.g., a knight in worn armor; a sleek smartphone; a vintage car",
            help="The main focus of your shot. Describe appearance, clothing, or key features.",
            key="subject_input"
        )
        st.session_state.form_data['subject'] = subject
        
        action = st.text_area(
            "🎭 Subject Action",
            value=st.session_state.form_data['action'],
            placeholder="e.g., walks toward camera confidently; rotates slowly; steam rises gently",
            help="Describe concrete, step-by-step actions. Use active verbs and avoid negatives.",
            key="action_input"
        )
        st.session_state.form_data['action'] = action
        
        extras = st.text_area(
            "✨ Secondary Details",
            value=st.session_state.form_data['extras'],
            placeholder="e.g., leaves rustle in wind; reflections shimmer; distant city lights",
            help="Optional atmospheric details that enhance the scene.",
            key="extras_input"
        )
        st.session_state.form_data['extras'] = extras
    
    # Step 2: Camera & Composition
    with st.expander("2️⃣ Camera & Composition", expanded=True):
        col_cam1, col_cam2 = st.columns(2)
        
        with col_cam1:
            cam_style = st.text_input(
                "📷 Camera Style",
                value=st.session_state.form_data['cam_style'],
                placeholder="e.g., handheld, tripod/static, FPV, dolly",
                help="How is the camera mounted or operated?",
                key="cam_style_input"
            )
            st.session_state.form_data['cam_style'] = cam_style
            
            cam_framing = st.text_input(
                "🖼️ Shot Framing",
                value=st.session_state.form_data['cam_framing'],
                placeholder="e.g., wide shot, medium, close-up, macro",
                help="How much of the subject is visible in frame?",
                key="cam_framing_input"
            )
            st.session_state.form_data['cam_framing'] = cam_framing
        
        with col_cam2:
            cam_movement = st.text_area(
                "🎥 Camera Movement",
                value=st.session_state.form_data['cam_movement'],
                placeholder="e.g., slow dolly-in; gentle pan left; arc around subject",
                help="Describe camera motion with explicit verbs. Avoid negative descriptions.",
                key="cam_movement_input"
            )
            st.session_state.form_data['cam_movement'] = cam_movement
            
            lens = st.text_input(
                "🔍 Lens & Optics",
                value=st.session_state.form_data['lens'],
                placeholder="e.g., 50mm; anamorphic; shallow DOF; macro",
                help="Technical lens specifications and optical effects.",
                key="lens_input"
            )
            st.session_state.form_data['lens'] = lens
    
    # Step 3: Aesthetics & Style
    with st.expander("3️⃣ Aesthetics, Lighting & Color", expanded=True):
        col_aes1, col_aes2 = st.columns(2)
        
        with col_aes1:
            style_tags = st.text_input(
                "🎨 Style Tags",
                value=st.session_state.form_data['style_tags'],
                placeholder="e.g., cinematic, photorealistic, editorial, minimalist",
                help="Overall aesthetic and visual style keywords.",
                key="style_tags_input"
            )
            st.session_state.form_data['style_tags'] = style_tags
            
            lighting = st.text_input(
                "💡 Lighting",
                value=st.session_state.form_data['lighting'],
                placeholder="e.g., soft golden backlight; dramatic side lighting; overcast skylight",
                help="Describe the quality, direction, and mood of lighting.",
                key="lighting_input"
            )
            st.session_state.form_data['lighting'] = lighting
        
        with col_aes2:
            color_grade = st.text_input(
                "🌈 Color Grade",
                value=st.session_state.form_data['color_grade'],
                placeholder="e.g., teal-and-orange; muted pastels; high contrast B&W",
                help="Color treatment and mood. Describe the overall color palette.",
                key="color_grade_input"
            )
            st.session_state.form_data['color_grade'] = color_grade
            
            vfx = st.text_input(
                "⚡ Visual Effects",
                value=st.session_state.form_data['vfx'],
                placeholder="e.g., volumetric light rays; subtle film grain; light bloom",
                help="Optional visual effects and post-processing elements.",
                key="vfx_input"
            )
            st.session_state.form_data['vfx'] = vfx
        
        aesthetic_strength = st.slider(
            "🎯 Aesthetic Strength",
            min_value=0,
            max_value=100,
            value=st.session_state.form_data['aesthetic_strength'],
            help="Creative leeway hint: Higher values = more stylized, Lower values = more literal",
            key="aesthetic_strength_input"
        )
        st.session_state.form_data['aesthetic_strength'] = aesthetic_strength
    
    # Step 4: Guidance
    with st.expander("4️⃣ Guidance & Constraints", expanded=False):
        guidance = st.text_input(
            "📋 Positive Guidance",
            value=st.session_state.form_data['guidance'],
            placeholder="e.g., subject centered; clean background; steady motion; sharp focus",
            help="Frame constraints positively (avoid 'don't' or 'without'). What SHOULD happen.",
            key="guidance_input"
        )
        st.session_state.form_data['guidance'] = guidance

with col_right:
    # Enhanced Live Preview
    aspect_hint = custom_aspect if aspect == "Custom" else aspect
    
    final_prompt = assemble_prompt(
        scene, subject, action, extras,
        cam_style, cam_framing, cam_movement, lens,
        style_tags, lighting, color_grade, vfx,
        aspect_hint, duration if "Video" in model else None, model, guidance, aesthetic_strength
    )
    
    # Validation
    errors, warnings = validate_prompt_fields(scene, subject, action)
    
    st.markdown("### 🔍 Live Preview")
    
    if errors:
        for error in errors:
            st.error(f"❌ {error}")
    
    if warnings:
        for warning in warnings:
            st.warning(f"⚠️ {warning}")
    
    # Enhanced preview container
    st.markdown("""
    <div class="preview-container">
        <h4>🎬 Generated Prompt</h4>
    </div>
    """, unsafe_allow_html=True)
    
    st.code(textwrap.fill(final_prompt, 100), language="text")
    
    # Prompt metrics
    col_met1, col_met2 = st.columns(2)
    with col_met1:
        st.metric("📝 Character Count", len(final_prompt))
    with col_met2:
        st.metric("🔤 Word Count", len(final_prompt.split()))
    
    # Metadata
    meta = {
        "aspect": aspect_hint,
        "duration": duration if "Video" in model else None,
        "seed": seed_val if seed_on else None,
        "aesthetic_strength": aesthetic_strength,
        "notes": notes,
        "preset_used": st.session_state.selected_preset,
        "built_at": dt.datetime.utcnow().isoformat() + "Z"
    }
    
    st.markdown("---")
    
    # Enhanced export options
    st.markdown("### 📤 Export Options")
    
    col_exp1, col_exp2 = st.columns(2)
    with col_exp1:
        st.download_button(
            "⬇️ Download TXT",
            data=final_prompt,
            file_name=f"runway_prompt_{dt.datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
            mime="text/plain",
            use_container_width=True,
            type="primary"
        )
    
    with col_exp2:
        st.download_button(
            "⬇️ Download JSON",
            data=json.dumps(export_payload(model, final_prompt, meta), indent=2, ensure_ascii=False),
            file_name=f"runway_prompt_{dt.datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
            mime="application/json",
            use_container_width=True
        )

# --------------- Enhanced Shot-List Builder ---------------
st.markdown("---")
st.markdown("### 🎞️ Shot-List Builder")

col_shot1, col_shot2, col_shot3 = st.columns([2, 2, 1])

with col_shot1:
    shot_title = st.text_input(
        "📋 Shot Title",
        placeholder="e.g., Shot 01 — Hero Entrance",
        help="Descriptive title for this shot in your sequence"
    )

with col_shot2:
    per_shot_seed = st.text_input(
        "🎲 Shot Seed (Optional)",
        placeholder="e.g., 98765",
        help="Specific seed for this shot (stored in metadata)"
    )

with col_shot3:
    add_shot_btn = st.button(
        "➕ Add Shot",
        type="primary",
        use_container_width=True,
        disabled=bool(errors)  # Disable if there are validation errors
    )

if add_shot_btn and not errors:
    new_shot = {
        "title": shot_title or f"Shot {len(st.session_state.shots)+1:02d}",
        "prompt": final_prompt,
        "meta": {
            **meta,
            "shot_seed": per_shot_seed if per_shot_seed.strip() else None
        }
    }
    st.session_state.shots.append(new_shot)
    st.success(f"✅ Added shot: {new_shot['title']}")
    st.rerun()

# Display current shot list with enhanced UI
if st.session_state.shots:
    st.markdown(f"#### 📊 Current Sequence ({len(st.session_state.shots)} shots)")
    
    # Shot list management controls
    col_mgmt1, col_mgmt2, col_mgmt3 = st.columns([1, 1, 1])
    
    with col_mgmt1:
        if st.button("🗑️ Clear All Shots", type="secondary"):
            st.session_state.shots = []
            st.rerun()
    
    # Display shots
    for i, shot in enumerate(st.session_state.shots):
        with st.expander(f"{i+1:02d}. {shot['title']}", expanded=False):
            col_shot_info1, col_shot_info2 = st.columns([3, 1])
            
            with col_shot_info1:
                st.code(textwrap.fill(shot["prompt"], 80), language="text")
            
            with col_shot_info2:
                st.json(shot["meta"])
                
                if st.button(f"🗑️ Remove", key=f"remove_shot_{i}"):
                    st.session_state.shots.pop(i)
                    st.rerun()
    
    # Enhanced sequence export
    st.markdown("#### 📤 Sequence Export")
    
    col_seq1, col_seq2 = st.columns(2)
    
    with col_seq1:
        separator = st.text_input(
            "🔗 Shot Separator",
            value="\n\n---\n\n",
            help="Text to separate shots in exported sequence"
        )
        
        sequence_text = separator.join([
            f"{i+1:02d}. {shot['title']}\n{shot['prompt']}" 
            for i, shot in enumerate(st.session_state.shots)
        ])
        
        st.download_button(
            "⬇️ Export Sequence TXT",
            data=sequence_text,
            file_name=f"runway_sequence_{dt.datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
            mime="text/plain",
            use_container_width=True
        )
    
    with col_seq2:
        sequence_json = {
            "model": model,
            "sequence": [
                {
                    "index": i+1,
                    "title": shot["title"],
                    "prompt": shot["prompt"],
                    "meta": shot["meta"]
                } for i, shot in enumerate(st.session_state.shots)
            ],
            "project_meta": {
                "notes": notes,
                "total_shots": len(st.session_state.shots),
                "created_at": dt.datetime.utcnow().isoformat() + "Z"
            }
        }
        
        st.download_button(
            "⬇️ Export Sequence JSON",
            data=json.dumps(sequence_json, indent=2, ensure_ascii=False),
            file_name=f"runway_sequence_{dt.datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
            mime="application/json",
            use_container_width=True
        )

# --------------- Enhanced Tips and References ---------------
st.markdown("---")
st.markdown("### 💡 Pro Tips & Best Practices")

tip_tabs = st.tabs(["🎯 Prompting", "🎬 Video", "🖼️ Image", "📚 Resources"])

with tip_tabs[0]:
    st.markdown("""
    **Essential Prompting Guidelines:**
    - 🎯 **Start simple, iterate gradually** — begin with basic elements, then add detail
    - 🎭 **Use concrete, active language** — "walks toward camera" vs "moving"
    - ⚡ **Focus on motion for video** — describe specific movements and camera work
    - 🚫 **Avoid negatives** — say what you want, not what you don't want
    - 📐 **Consider aspect ratio** — affects composition and framing decisions
    """)

with tip_tabs[1]:
    st.markdown("""
    **Video Generation Best Practices:**
    - 🎥 **Motion-first approach** — prioritize movement description in your text
    - 📸 **Let reference images handle style** — use text for motion, images for look
    - ⚡ **Start with Turbo** — iterate quickly, then switch to Gen-4 for final quality
    - ⏱️ **Begin with 5s clips** — easier to control and faster to generate
    - 🎬 **Describe camera movement explicitly** — "slow dolly-in", "pan left"
    """)

with tip_tabs[2]:
    st.markdown("""
    **Image Generation Tips:**
    - 🎨 **Balance prompt complexity** — too simple = less control, too complex = confusion
    - 🎯 **Use Aesthetic Range wisely** — higher values = more creative interpretation
    - 📐 **Aspect ratio affects composition** — choose based on your subject and framing
    - 🖼️ **Reference images are powerful** — combine with minimal text for best results
    - ✨ **Focus on lighting and mood** — these have major impact on final image
    """)

with tip_tabs[3]:
    st.markdown("""
    **Official Runway Resources:**
    - 📖 [Gen-4 Video Prompting Guide](https://help.runwayml.com) — Motion-focused text strategies
    - 🖼️ [Gen-4 Image Prompting Guide](https://help.runwayml.com) — Style and composition tips  
    - 🎬 [Creating with Gen-4 Video](https://help.runwayml.com) — Duration and quality settings
    - 📚 [Gen-3 Alpha Guide](https://help.runwayml.com) — Camera/subject/scene structure
    - 🔗 [Reference Usage Guide](https://help.runwayml.com) — Combining images with prompts
    """)

# --------------- Footer ---------------
st.markdown("---")
st.markdown("""
<div style="text-align: center; padding: 2rem; background: linear-gradient(90deg, #f8fafc 0%, #f1f5f9 100%); border-radius: 10px; margin-top: 2rem;">
    <h4>🎬 Runway Prompt Builder Pro v2.0</h4>
    <p>Enhanced with better UX, visual design, and workflow optimization</p>
    <p><em>Ready to create amazing AI-generated content? Start with a preset or build from scratch!</em></p>
</div>
""", unsafe_allow_html=True)