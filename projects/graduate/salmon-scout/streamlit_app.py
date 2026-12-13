from datetime import date
from hashlib import sha256
from io import BytesIO
from pathlib import Path

import altair as alt
import folium
import pandas as pd
import streamlit as st
import torch
from PIL import Image, ImageOps
from torch import nn
from torchvision import models, transforms
from streamlit_folium import st_folium


MODEL_PATH = Path(__file__).with_name("model_j_checkpoint.pt")
IMAGE_SIZE = 384
IMAGENET_MEAN = [0.485, 0.456, 0.406]
IMAGENET_STD = [0.229, 0.224, 0.225]

EVALUATION_TRANSFORM = transforms.Compose([
    transforms.Resize((IMAGE_SIZE, IMAGE_SIZE)),
    transforms.ToTensor(),
    transforms.Normalize(IMAGENET_MEAN, IMAGENET_STD),
])


@st.cache_resource
def load_salmon_model():
    """Load the final validation-selected Model J checkpoint once."""
    checkpoint = torch.load(
        MODEL_PATH,
        map_location="cpu",
        weights_only=True,
    )
    class_names = checkpoint["class_names"]

    model = models.resnet50(weights=None)
    model.fc = nn.Linear(model.fc.in_features, len(class_names))
    model.load_state_dict(checkpoint["model_state_dict"])
    model.eval()

    return model, class_names


def predict_image(image, model, class_names):
    """Return every species probability in descending order."""
    image_tensor = EVALUATION_TRANSFORM(image).unsqueeze(0)

    with torch.inference_mode():
        logits = model(image_tensor)
        probabilities = torch.softmax(logits, dim=1)[0]

    order = torch.argsort(probabilities, descending=True)
    return [
        {
            "Species": class_names[index].title(),
            "Probability": float(probabilities[index]),
        }
        for index in order.tolist()
    ]


def render_prediction_results(predictions):
    """Display the stored prediction without rerunning the model."""
    best_prediction = predictions[0]
    best_species = best_prediction["Species"]
    best_probability = best_prediction["Probability"]

    st.subheader(f"Prediction: {best_species}")
    st.metric("Species probability", f"{best_probability:.1%}")

    if best_probability < 0.50:
        st.warning(
            "The model is uncertain about this photograph. Consider "
            "the alternative predictions below."
        )

    st.subheader("Top three species")
    top_predictions = pd.DataFrame(predictions[:3])
    result_columns = st.columns(3)
    for rank, (column, prediction) in enumerate(
        zip(result_columns, predictions[:3]),
        start=1,
    ):
        column.metric(
            f"#{rank} {prediction['Species']}",
            f"{prediction['Probability']:.1%}",
        )

    probability_chart = (
        alt.Chart(top_predictions)
        .mark_bar(cornerRadiusEnd=2)
        .encode(
            x=alt.X(
                "Probability:Q",
                title="Species probability",
                axis=alt.Axis(format="%"),
                scale=alt.Scale(domain=[0, 1]),
            ),
            y=alt.Y(
                "Species:N",
                title=None,
                sort=alt.EncodingSortField(
                    field="Probability",
                    order="descending",
                ),
            ),
            color=alt.Color(
                "Probability:Q",
                legend=None,
                scale=alt.Scale(
                    domain=[0, 1],
                    range=["#aeb9be", "#c9473a"],
                ),
            ),
            tooltip=[
                alt.Tooltip("Species:N"),
                alt.Tooltip("Probability:Q", format=".1%"),
            ],
        )
        .properties(height=210)
    )
    probability_labels = (
        alt.Chart(top_predictions)
        .mark_text(
            align="left",
            baseline="middle",
            dx=5,
            color="#eef4f5",
        )
        .encode(
            x=alt.X("Probability:Q"),
            y=alt.Y(
                "Species:N",
                sort=alt.EncodingSortField(
                    field="Probability",
                    order="descending",
                ),
            ),
            text=alt.Text("Probability:Q", format=".1%"),
        )
    )
    combined_probability_chart = (
        probability_chart + probability_labels
    ).configure_view(
        strokeOpacity=0
    ).configure_axis(
        labelColor="#dbe7ea",
        titleColor="#dbe7ea",
        gridColor="#315064",
        domainColor="#597785",
        tickColor="#597785",
    )
    st.altair_chart(
        combined_probability_chart,
        use_container_width=True,
    )

    st.caption(
        "This is an experimental image classifier, not a definitive "
        "biological identification. Image quality, life stage, and "
        "similar-looking species can affect the prediction."
    )


st.set_page_config(
    page_title="BC Salmon Scout",
    page_icon="🐟",
    layout="centered",
)

st.markdown(
    """
    <style>
    .stApp {
        background-color: #061b2a;
        background-image:
            url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='180' height='80' viewBox='0 0 180 80'%3E%3Cpath d='M0 20 Q45 0 90 20 T180 20' fill='none' stroke='%2368a4b5' stroke-opacity='.09' stroke-width='2'/%3E%3Cpath d='M0 60 Q45 40 90 60 T180 60' fill='none' stroke='%2368a4b5' stroke-opacity='.06' stroke-width='2'/%3E%3C/svg%3E"),
            linear-gradient(
                135deg,
                rgba(46, 125, 151, 0.18) 0%,
                transparent 38%
            ),
            linear-gradient(
                180deg,
                #061b2a 0%,
                #0a2b3e 48%,
                #071d2c 100%
            );
        background-size: 180px 80px, 100% 100%, 100% 100%;
        background-attachment: fixed;
    }
    [data-testid="stHeader"] {
        background: rgba(6, 27, 42, 0.92);
    }
    .field-header {
        position: relative;
        overflow: hidden;
        padding: 1.45rem 1.6rem 1.25rem;
        margin-bottom: 1.4rem;
        border: 1px solid #476778;
        border-left: 7px solid #d54b3e;
        border-radius: 3px;
        color: #eef4f5;
        background: linear-gradient(115deg, #0a2d40 0%, #0e384b 72%, #243f49 100%);
    }
    .field-kicker {
        display: flex;
        justify-content: space-between;
        gap: 1rem;
        padding-bottom: 0.75rem;
        border-bottom: 1px solid rgba(183, 199, 205, 0.34);
        color: #b9c9ce;
        font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
        font-size: 0.72rem;
        font-weight: 700;
        letter-spacing: 0.13em;
        text-transform: uppercase;
    }
    .field-kicker span:first-child {
        color: #ef786c;
    }
    .field-main {
        display: grid;
        grid-template-columns: 76px 1fr;
        gap: 1.2rem;
        align-items: center;
        padding: 1.15rem 0 0.8rem;
    }
    .bc-mark {
        display: flex;
        min-height: 70px;
        flex-direction: column;
        justify-content: center;
        border: 1px solid #9eafb5;
        color: #eef4f5;
        text-align: center;
        font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
        line-height: 1;
    }
    .bc-mark strong {
        font-size: 1.6rem;
        letter-spacing: 0.08em;
    }
    .bc-mark small {
        margin-top: 0.4rem;
        color: #ef786c;
        font-size: 0.58rem;
        letter-spacing: 0.12em;
    }
    .field-header h1 {
        margin: 0;
        font-family: Georgia, "Times New Roman", serif;
        font-size: 2.7rem;
        font-weight: 600;
        letter-spacing: -0.035em;
        line-height: 1;
    }
    .field-header p {
        max-width: 36rem;
        margin: 0.55rem 0 0;
        color: #cbd9dd;
        font-size: 0.98rem;
    }
    .salmon-spectrum {
        height: 5px;
        background: linear-gradient(90deg, #aeb9be 0%, #e7edef 46%, #d54b3e 100%);
    }
    div[data-testid="stMetric"] {
        padding: 1rem;
        border: 1px solid #3d5d6c;
        border-radius: 3px;
        background: #0d3042;
    }
    [data-testid="stExpander"] {
        border: 1px solid #3d5d6c;
        border-radius: 3px;
        background: #0d3042;
    }
    [data-testid="stFileUploaderDropzone"] {
        border-color: #577684;
        border-radius: 3px;
        background: #0b2838;
    }
    [data-testid="stAlert"] {
        border: 1px solid #385a6a;
        background: #0f3145;
    }
    div.stButton > button[kind="primary"] {
        background: #c9473a;
        border-color: #c9473a;
    }
    div.stButton > button[kind="primary"]:hover {
        background: #ac382e;
        border-color: #ac382e;
    }
    .coming-soon-card {
        padding: 1.4rem 1.5rem;
        border: 1px dashed #c9473a;
        border-radius: 3px;
        background: linear-gradient(
            120deg,
            #0b2a3c 0%,
            #12394d 55%,
            #5c2b31 100%
        );
        color: #f2f6f7;
    }
    .coming-soon-card h3 {
        margin: 0.65rem 0 0.35rem;
    }
    .coming-soon-card p {
        margin: 0.25rem 0;
        color: #e7eff1;
    }
    .coming-soon-pill {
        display: inline-block;
        padding: 0.25rem 0.65rem;
        border-radius: 2px;
        color: white;
        background: #c9473a;
        font-size: 0.76rem;
        font-weight: 700;
        letter-spacing: 0.08em;
    }
    .field-note {
        padding: 1rem 1.1rem;
        border-left: 4px solid #6f8e9b;
        background: #0d3042;
        color: #cbd9dd;
    }
    .field-note strong {
        color: #eef4f5;
        font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
        font-size: 0.76rem;
        letter-spacing: 0.1em;
    }
    .architecture-scroll {
        width: 100%;
        overflow-x: auto;
        padding: 0.35rem 0 0.85rem;
    }
    .architecture-flow {
        display: flex;
        min-width: 1160px;
        align-items: stretch;
    }
    .model-stage {
        flex: 1 1 0;
        min-width: 118px;
        min-height: 102px;
        padding: 0.68rem;
        border: 1px solid #476778;
        border-top: 3px solid #9eafb5;
        background: #092839;
    }
    .model-stage.initial-stage {
        flex-grow: 1.35;
    }
    .model-stage strong {
        display: block;
        color: #eef4f5;
        font-size: 0.84rem;
    }
    .model-stage span {
        display: block;
        margin-top: 0.3rem;
        color: #b8cbd1;
        font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
        font-size: 0.68rem;
        line-height: 1.35;
    }
    .flow-arrow {
        position: relative;
        flex: 0 0 25px;
        min-width: 25px;
    }
    .flow-arrow::before {
        content: "";
        position: absolute;
        top: 50%;
        right: 4px;
        left: 3px;
        height: 1px;
        background: #7e98a3;
    }
    .flow-arrow::after {
        content: "";
        position: absolute;
        top: calc(50% - 4px);
        right: 2px;
        width: 7px;
        height: 7px;
        border-top: 1px solid #7e98a3;
        border-right: 1px solid #7e98a3;
        transform: rotate(45deg);
    }
    .model-specs {
        display: grid;
        grid-template-columns: repeat(4, minmax(0, 1fr));
        margin-top: 0.35rem;
        border-top: 1px solid #476778;
        border-left: 1px solid #476778;
    }
    .spec-item {
        min-height: 70px;
        padding: 0.65rem 0.75rem;
        border-right: 1px solid #476778;
        border-bottom: 1px solid #476778;
        background: #0a2b3d;
    }
    .spec-label {
        display: block;
        color: #8fa9b3;
        font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
        font-size: 0.62rem;
        letter-spacing: 0.08em;
        text-transform: uppercase;
    }
    .spec-value {
        display: block;
        margin-top: 0.28rem;
        color: #eef4f5;
        font-size: 0.78rem;
        line-height: 1.3;
    }
    .improvement-path {
        margin-top: 0.9rem;
        padding: 0.9rem 1rem;
        border-left: 4px solid #d54b3e;
        background: #092839;
        color: #cbd9dd;
        font-size: 0.86rem;
        line-height: 1.55;
    }
    .improvement-path strong {
        color: #eef4f5;
    }
    .improvement-path .path-line {
        display: block;
        margin: 0.35rem 0;
        color: #ef786c;
        font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
        font-weight: 700;
        letter-spacing: 0.03em;
    }
    .experiment-table {
        width: 100%;
        margin-top: 0.7rem;
        border-collapse: collapse;
        font-size: 0.78rem;
    }
    .experiment-table th,
    .experiment-table td {
        padding: 0.42rem 0.5rem;
        border: 1px solid #476778;
        text-align: left;
    }
    .experiment-table th {
        color: #eef4f5;
        background: #0d3042;
    }
    .experiment-table tr.retained td {
        color: #eef4f5;
        background: rgba(213, 75, 62, 0.16);
    }
    .experiment-table tr.rejected td {
        color: #9fb3ba;
        background: rgba(7, 29, 44, 0.58);
    }
    .decision-retained {
        color: #ef786c;
        font-weight: 700;
    }
    .decision-rejected {
        color: #9fb3ba;
    }
    .order-caveat {
        display: block;
        margin-top: 0.65rem;
        color: #8fa9b3;
        font-size: 0.7rem;
        font-style: italic;
    }
    .report-checks {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 0.55rem;
        margin: 0.8rem 0;
    }
    .report-check {
        padding: 0.65rem 0.75rem;
        border: 1px solid #476778;
        border-left: 4px solid #6f8791;
        background: #092839;
        color: #b8cbd1;
        font-size: 0.82rem;
    }
    .report-check.ready {
        border-left-color: #d54b3e;
        color: #eef4f5;
    }
    @media (max-width: 640px) {
        .field-kicker {
            flex-direction: column;
            gap: 0.35rem;
        }
        .field-main {
            grid-template-columns: 58px 1fr;
        }
        .bc-mark {
            min-height: 58px;
        }
        .field-header h1 {
            font-size: 2rem;
        }
        .report-checks,
        .model-specs {
            grid-template-columns: 1fr 1fr;
        }
    }
    </style>

    <div class="field-header">
        <div class="field-kicker">
            <span>British Columbia</span>
            <span>Field prototype 01</span>
        </div>
        <div class="field-main">
            <div class="bc-mark">
                <strong>BC</strong>
                <small>SALMON</small>
            </div>
            <div>
                <h1>Salmon Scout</h1>
                <p>
                    A photo-based salmon species classifier with a prototype
                    catch-location record for British Columbia.
                </p>
            </div>
        </div>
        <div class="salmon-spectrum"></div>
    </div>
    """,
    unsafe_allow_html=True,
)

with st.expander("Model notes · ResNet-50 / Model J"):
    st.markdown(
        """
        <div class="architecture-scroll">
            <div class="architecture-flow">
                <div class="model-stage">
                    <strong>Input</strong><span>384 × 384 × 3<br>ImageNet normalization</span>
                </div>
                <div class="flow-arrow"></div>
                <div class="model-stage initial-stage">
                    <strong>Initial convolution and pooling</strong><span>7 × 7 convolution · 64 channels<br>Batch normalization → ReLU → max pooling</span>
                </div>
                <div class="flow-arrow"></div>
                <div class="model-stage">
                    <strong>Layer 1</strong><span>3 bottlenecks<br>256 channels</span>
                </div>
                <div class="flow-arrow"></div>
                <div class="model-stage">
                    <strong>Layer 2</strong><span>4 bottlenecks<br>512 channels</span>
                </div>
                <div class="flow-arrow"></div>
                <div class="model-stage">
                    <strong>Layer 3</strong><span>6 bottlenecks<br>1,024 channels</span>
                </div>
                <div class="flow-arrow"></div>
                <div class="model-stage">
                    <strong>Layer 4</strong><span>3 bottlenecks<br>2,048 channels</span>
                </div>
                <div class="flow-arrow"></div>
                <div class="model-stage">
                    <strong>Global pool</strong><span>2,048 features<br>Average pooling</span>
                </div>
                <div class="flow-arrow"></div>
                <div class="model-stage">
                    <strong>Output</strong><span>Linear 2,048 → 7<br>Softmax probabilities</span>
                </div>
            </div>
        </div>
        <div class="model-specs">
            <div class="spec-item"><span class="spec-label">Network</span><span class="spec-value">ResNet-50 · 50 weighted layers</span></div>
            <div class="spec-item"><span class="spec-label">Activation</span><span class="spec-value">ReLU hidden activations</span></div>
            <div class="spec-item"><span class="spec-label">Parameters</span><span class="spec-value">23.5 million total</span></div>
            <div class="spec-item"><span class="spec-label">Classes</span><span class="spec-value">7 salmon species</span></div>
            <div class="spec-item"><span class="spec-label">Initial weights</span><span class="spec-value">ImageNet IMAGENET1K_V2</span></div>
            <div class="spec-item"><span class="spec-label">Optimizer</span><span class="spec-value">Adam</span></div>
            <div class="spec-item"><span class="spec-label">Learning rate</span><span class="spec-value">0.0001</span></div>
            <div class="spec-item"><span class="spec-label">Loss</span><span class="spec-value">Cross-entropy · label smoothing 0.1</span></div>
            <div class="spec-item"><span class="spec-label">Fine-tuning scope</span><span class="spec-value">Layer 4 and classifier</span></div>
            <div class="spec-item"><span class="spec-label">Training transform</span><span class="spec-value">Careful augmentation</span></div>
            <div class="spec-item"><span class="spec-label">Batch size</span><span class="spec-value">8 images</span></div>
            <div class="spec-item"><span class="spec-label">Training limit</span><span class="spec-value">50 epochs maximum</span></div>
            <div class="spec-item"><span class="spec-label">Early stopping</span><span class="spec-value">Patience of 6 epochs</span></div>
        </div>
        <div class="improvement-path">
            <strong>How Model J was selected</strong>
            <span class="path-line">A → C → D → F → J</span>
            <table class="experiment-table">
                <thead>
                    <tr><th>Model</th><th>Decision tested</th><th>Outcome</th></tr>
                </thead>
                <tbody>
                    <tr class="retained"><td>A</td><td>Frozen-classifier baseline</td><td class="decision-retained">Retained</td></tr>
                    <tr class="rejected"><td>B</td><td>Conservative crop</td><td class="decision-rejected">Not retained</td></tr>
                    <tr class="retained"><td>C</td><td>Careful augmentation</td><td class="decision-retained">Retained</td></tr>
                    <tr class="retained"><td>D</td><td>Layer 4 fine-tuning</td><td class="decision-retained">Retained</td></tr>
                    <tr class="rejected"><td>E</td><td>Lower learning rate</td><td class="decision-rejected">Not retained</td></tr>
                    <tr class="retained"><td>F</td><td>384-pixel resolution</td><td class="decision-retained">Retained</td></tr>
                    <tr class="rejected"><td>G</td><td>Final bottleneck only</td><td class="decision-rejected">Not retained</td></tr>
                    <tr class="rejected"><td>H</td><td>Classifier dropout</td><td class="decision-rejected">Not retained</td></tr>
                    <tr class="rejected"><td>I</td><td>Weight decay</td><td class="decision-rejected">Not retained</td></tr>
                    <tr class="retained"><td>J</td><td>Label smoothing</td><td class="decision-retained">Retained</td></tr>
                    <tr class="rejected"><td>K</td><td>Separate backbone learning rate</td><td class="decision-rejected">Not retained</td></tr>
                    <tr class="rejected"><td>L</td><td>Learning-rate scheduler</td><td class="decision-rejected">Not retained</td></tr>
                    <tr class="rejected"><td>M</td><td>SGD optimizer</td><td class="decision-rejected">Not retained</td></tr>
                    <tr class="rejected"><td>N</td><td>Smaller ResNet-18 architecture</td><td class="decision-rejected">Not retained</td></tr>
                </tbody>
            </table>
            <small class="order-caveat">
                The order of testing may have affected the outcome because a
                rejected feature could perform differently when combined with
                another setting.
            </small>
        </div>
        """,
        unsafe_allow_html=True,
    )

with st.expander("Model performance statistics"):
    performance_statistics = pd.DataFrame(
        {
            "Dataset": ["Training", "Validation", "Test"],
            "Accuracy": ["100.00%", "80.00%", "78.57%"],
            "Error rate": ["0.00%", "20.00%", "21.43%"],
        }
    )
    st.table(performance_statistics.set_index("Dataset"))
    st.caption(
        "Training and validation statistics use Model J's selected "
        "epoch-16 checkpoint. Test performance was measured once on the "
        "reserved 140-image test set."
    )

uploaded_file = st.file_uploader(
    "01 — Add a salmon photograph",
    type=["jpg", "jpeg", "png"],
)

current_image_signature = None
if uploaded_file is None:
    st.session_state.pop("image_signature", None)
    st.session_state.pop("prediction_results", None)
    st.session_state.pop("submitted_report_signature", None)
    st.markdown(
        """
        <div class="field-note">
            <strong>PHOTO INPUT</strong><br>
            Upload a clear JPG or PNG photograph to begin the field ID.
        </div>
        """,
        unsafe_allow_html=True,
    )
else:
    image_bytes = uploaded_file.getvalue()
    current_image_signature = sha256(image_bytes).hexdigest()

    if st.session_state.get("image_signature") != current_image_signature:
        st.session_state["image_signature"] = current_image_signature
        st.session_state.pop("prediction_results", None)
        st.session_state.pop("submitted_report_signature", None)

    image = ImageOps.exif_transpose(
        Image.open(BytesIO(image_bytes))
    ).convert("RGB")
    st.image(image, caption="Uploaded photograph", use_container_width=True)

    if st.button(
        "Run species identification",
        type="primary",
        use_container_width=True,
    ):
        if not MODEL_PATH.exists():
            st.error(
                "The model file is missing. Add model_j_checkpoint.pt "
                "beside streamlit_app.py."
            )
            st.stop()

        with st.spinner("Examining the photograph..."):
            model, class_names = load_salmon_model()
            predictions = predict_image(image, model, class_names)
            st.session_state["prediction_results"] = predictions

    stored_predictions = st.session_state.get("prediction_results")
    if stored_predictions is not None:
        render_prediction_results(stored_predictions)

st.divider()
st.subheader("02 — Add catch details")
st.write(
    "Click the map where in British Columbia the fish was caught. This "
    "prototype records the coordinates so a future version could connect "
    "the predicted species to location-specific provincial and federal "
    "fishing regulations."
)
st.caption(
    "The selected location is not currently checked against fishing laws "
    "and is stored only for the current app session."
)

catch_date = st.date_input(
    "Catch date",
    value=None,
    max_value=date.today(),
    format="YYYY-MM-DD",
    key="catch_date",
    help="Required only when submitting the prototype catch report.",
)

if catch_date is not None:
    st.caption(f"Recorded catch date: {catch_date:%B %d, %Y}")

selected_location = st.session_state.get("catch_location")
if selected_location is None:
    map_center = [54.4, -125.5]
    map_zoom = 5
else:
    map_center = list(selected_location)
    map_zoom = 8

catch_map = folium.Map(
    location=map_center,
    zoom_start=map_zoom,
    tiles="OpenStreetMap",
    control_scale=True,
)

if selected_location is None:
    catch_map.fit_bounds([
        [48.3, -139.1],
        [60.1, -114.0],
    ])

if selected_location is not None:
    folium.Marker(
        location=list(selected_location),
        tooltip="Selected catch location",
        icon=folium.Icon(color="red", icon="info-sign"),
    ).add_to(catch_map)

map_result = st_folium(
    catch_map,
    height=410,
    use_container_width=True,
    returned_objects=["last_clicked"],
    key="catch_location_map",
)

clicked_location = map_result.get("last_clicked") if map_result else None
if clicked_location is not None:
    new_location = (
        round(clicked_location["lat"], 5),
        round(clicked_location["lng"], 5),
    )
    if new_location != selected_location:
        st.session_state["catch_location"] = new_location
        st.rerun()

if selected_location is not None:
    location_column, clear_column = st.columns([3, 1])
    location_column.success(
        "Selected location: "
        f"{selected_location[0]:.5f}, {selected_location[1]:.5f}"
    )
    if clear_column.button("Clear location", use_container_width=True):
        del st.session_state["catch_location"]
        st.rerun()

st.subheader("Prototype catch report")
report_predictions = st.session_state.get("prediction_results")
prediction_ready = (
    current_image_signature is not None
    and report_predictions is not None
)
date_ready = catch_date is not None
location_ready = selected_location is not None
report_ready = prediction_ready and date_ready and location_ready

prediction_class = "ready" if prediction_ready else "missing"
date_class = "ready" if date_ready else "missing"
location_class = "ready" if location_ready else "missing"
prediction_label = "Ready" if prediction_ready else "Required"
date_label = "Ready" if date_ready else "Required"
location_label = "Ready" if location_ready else "Required"

st.markdown(
    f"""
    <div class="report-checks">
        <div class="report-check {prediction_class}">
            <strong>Species prediction</strong><br>{prediction_label}
        </div>
        <div class="report-check {date_class}">
            <strong>Catch date</strong><br>{date_label}
        </div>
        <div class="report-check {location_class}">
            <strong>BC location</strong><br>{location_label}
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

current_report_signature = None
if report_ready:
    current_report_signature = (
        current_image_signature,
        report_predictions[0]["Species"],
        catch_date.isoformat(),
        selected_location[0],
        selected_location[1],
    )

if st.button(
    "Submit prototype catch report",
    type="primary",
    use_container_width=True,
    disabled=not report_ready,
):
    st.session_state[
        "submitted_report_signature"
    ] = current_report_signature

if (
    current_report_signature is not None
    and st.session_state.get("submitted_report_signature")
    == current_report_signature
):
    st.success(
        "Report received. The species prediction, catch date, and selected "
        "BC location are recorded for this session only. "
        "No regulatory or legal assessment has been performed."
    )
elif not report_ready:
    st.caption(
        "Complete all three requirements to enable the prototype report."
    )

st.markdown(
    """
    <div class="coming-soon-card">
        <span class="coming-soon-pill">CONCEPT ONLY · NOT FUNCTIONAL</span>
        <h3>03 — Future regulation guidance</h3>
        <p>Proposed: BC location · Catch date · Current fishing regulations</p>
        <p>
            This is an idea for a future feature. It would combine the species
            prediction, catch date and British Columbia location with current,
            authoritative regulations to help users understand applicable
            seasons, limits and restrictions.
        </p>
        <p>
            <strong>
                This feature does not currently work. The prototype does not
                retrieve regulations, determine whether a catch is legal or
                provide legal guidance.
            </strong>
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)
