import streamlit as st
import tempfile
import cv2

from quality.quality_gate import quality_gate

st.set_page_config(
    page_title="Fingerprint Quality Assessment",
    page_icon="🖐",
    layout="wide"
)

st.title("🖐 Fingerprint Quality Assessment")

st.write(
    "Upload a fingerprint image to evaluate its quality."
)

uploaded_file = st.file_uploader(
    "Choose Fingerprint Image",
    type=["jpg","jpeg","png"]
)

if uploaded_file is not None:

    temp = tempfile.NamedTemporaryFile(
        delete=False,
        suffix=".jpg"
    )

    temp.write(uploaded_file.read())

    image_path = temp.name

    result = quality_gate(image_path)

    image = cv2.imread(image_path)

    image = cv2.cvtColor(
        image,
        cv2.COLOR_BGR2RGB
    )

    st.image(
        image,
        caption="Uploaded Fingerprint",
        width=350
    )

    st.divider()

    col1,col2 = st.columns(2)

    with col1:

        st.subheader("Quality Checks")

        blur = result["blur"]

        if blur["is_blurry"]:
            st.error(
                f"Blur : FAIL ({blur['blur_score']})"
            )
        else:
            st.success(
                f"Blur : PASS ({blur['blur_score']})"
            )

        b = result["brightness"]

        if b["too_dark"]:
            st.error("Brightness : Too Dark")

        elif b["too_bright"]:
            st.error("Brightness : Too Bright")

        else:
            st.success("Brightness : Good")

        g = result["glare"]

        if g["has_glare"]:
            st.error(
                f"Glare : {g['glare_fraction']}"
            )

        else:
            st.success(
                f"Glare : {g['glare_fraction']}"
            )

        roi = result["roi"]

        if roi["roi_complete"]:
            st.success(
                f"ROI : {roi['roi_fraction']}"
            )

        else:
            st.error(
                f"ROI : {roi['roi_fraction']}"
            )

        ridge = result["ridge"]

        if ridge["ridges_clear"]:
            st.success(
                f"Ridge : {ridge['ridge_score']}"
            )

        else:
            st.error(
                f"Ridge : {ridge['ridge_score']}"
            )

    with col2:

        st.subheader("Final Result")

        score = result["composite_score"]

        st.metric(
            "Composite Score",
            f"{score}/100"
        )

        st.progress(score/100)

        if result["passed"]:
            st.success(
                "✅ PASS"
            )
        else:
            st.error(
                "❌ FAIL"
            )

        st.subheader("Guidance")

        for msg in result["guidance"]:
            st.info(msg)