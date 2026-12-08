"""Entry point aplikasi web Gradio QualiFresh (desain Fresh Eco-Natural)."""

from __future__ import annotations

from typing import Any

import gradio as gr
from PIL import Image

from qualifresh.config import MODEL_PATH
from qualifresh.inference import (
    PredictionResult,
    load_model,
    predict_condition,
    prepare_image,
)
from qualifresh.knowledge_base import get_produce_options

try:
    import spaces

    _gpu_decorator = spaces.GPU
except ImportError:  # pragma: no cover

    def _gpu_decorator(fn: Any = None, **_kwargs: Any) -> Any:
        """Fallback dekorator no-op saat dijalankan di luar Hugging Face ZeroGPU."""
        if fn is None:
            return lambda func: func
        return fn
from qualifresh.recommendations import build_recommendation
from qualifresh.ui import (
    CUSTOM_CSS,
    format_label_probabilities,
    render_card_header_html,
    render_disclaimer_html,
    render_empty_result_html,
    render_error_html,
    render_hero_html,
    render_result_html,
)


def _initialize_model() -> tuple[Any | None, str | None]:
    """Memuat model Keras satu kali saat aplikasi startup."""
    if not MODEL_PATH.exists():
        return None, (
            "File model tidak ditemukan di `model/qualifresh.keras`. "
            "Pastikan file model tersedia sebelum menjalankan aplikasi."
        )
    try:
        return load_model(str(MODEL_PATH)), None
    except Exception as exc:
        return None, (
            f"Model gagal dimuat dari `model/qualifresh.keras`: {exc}. "
            "Periksa kompatibilitas versi TensorFlow/Keras atau integritas file model."
        )


MODEL, MODEL_LOAD_ERROR = _initialize_model()


@_gpu_decorator(duration=30)
def _predict_with_default_model(prepared_image: Image.Image) -> PredictionResult:
    """Menjalankan inferensi menggunakan model utama (kompatibel dengan ZeroGPU)."""
    active_model = load_model(str(MODEL_PATH))
    return predict_condition(model=active_model, image=prepared_image)


def run_analysis(
    image: Image.Image | None,
    produce_name: str,
    prev_summary: str | None,
    prev_fun_fact: str | None,
    *,
    model: Any | None = MODEL,
    model_error: str | None = MODEL_LOAD_ERROR,
) -> tuple[dict[str, Any], str, str | None, str | None]:
    """Menjalankan preprocessing 224x224, inferensi, dan penyusunan rekomendasi."""
    if model is None:
        error_msg = model_error or "Model tidak tersedia."
        return (
            gr.update(value=None, visible=False),
            render_error_html(error_msg),
            prev_summary,
            prev_fun_fact,
        )

    if image is None:
        return (
            gr.update(value=None, visible=False),
            render_error_html(
                "Unggah atau ambil foto bahan terlebih dahulu sebelum menekan tombol Analisis."
            ),
            prev_summary,
            prev_fun_fact,
        )

    try:
        prepared_image = prepare_image(image)
        prediction = (
            _predict_with_default_model(prepared_image)
            if model is MODEL
            else predict_condition(model=model, image=prepared_image)
        )
        recommendation = build_recommendation(
            produce_name=produce_name,
            status=prediction.status,
            previous_summary=prev_summary,
            previous_fun_fact=prev_fun_fact,
        )
    except Exception as exc:
        return (
            gr.update(value=None, visible=False),
            render_error_html(f"Terjadi kesalahan saat memproses prediksi: {exc}"),
            prev_summary,
            prev_fun_fact,
        )

    return (
        gr.update(value=format_label_probabilities(prediction), visible=True),
        render_result_html(prediction, recommendation),
        recommendation.status_summary,
        recommendation.fun_fact,
    )


def _handle_analyze(
    image: Image.Image | None,
    produce_name: str,
    prev_summary: str | None,
    prev_fun_fact: str | None,
) -> tuple[dict[str, Any], str, str | None, str | None]:
    """Handler tombol Analisis untuk Gradio Blocks."""
    return run_analysis(image, produce_name, prev_summary, prev_fun_fact)


def _handle_clear() -> tuple[None, dict[str, Any], str, None, None]:
    """Mengosongkan input foto serta mengembalikan panel hasil ke state awal."""
    return (
        None,
        gr.update(value=None, visible=False),
        render_empty_result_html(),
        None,
        None,
    )


def build_demo() -> gr.Blocks:
    """Membangun antarmuka Gradio Blocks 2-kolom berkonsep Card-Based Minimalis."""
    produce_options = get_produce_options()
    initial_result_html = (
        render_error_html(MODEL_LOAD_ERROR)
        if MODEL_LOAD_ERROR is not None
        else render_empty_result_html()
    )

    with gr.Blocks(title="QualiFresh — Asisten Evaluasi Kesegaran Visual") as blocks:
        prev_summary_state = gr.State(value=None)
        prev_fun_fact_state = gr.State(value=None)

        gr.HTML(value=render_hero_html())

        with gr.Row(equal_height=True, elem_classes=["qf-workspace-row"]):
            with gr.Column(scale=1, elem_classes=["qf-panel-card"]):
                gr.HTML(
                    value=render_card_header_html(
                        "Input Bahan & Foto",
                        "Pilih jenis bahan dan unggah foto kondisi terkini.",
                    )
                )
                produce_dropdown = gr.Dropdown(
                    choices=produce_options,
                    value=produce_options[0],
                    label="Jenis Buah / Sayuran",
                )
                image_input = gr.Image(
                    sources=["upload", "webcam"],
                    type="pil",
                    image_mode="RGB",
                    label="Foto Bahan (JPG / PNG / Kamera)",
                    height=270,
                )
                with gr.Row():
                    analyze_btn = gr.Button(
                        "Analisis",
                        variant="primary",
                        scale=2,
                        elem_classes=["qf-btn-primary"],
                    )
                    clear_btn = gr.Button(
                        "Hapus",
                        variant="secondary",
                        scale=1,
                        elem_classes=["qf-btn-secondary"],
                    )

            with gr.Column(scale=1, elem_classes=["qf-panel-card"]):
                gr.HTML(
                    value=render_card_header_html(
                        "Hasil Analisis",
                        "Status kesegaran, estimasi simpan, dan saran penanganan.",
                    )
                )
                result_html = gr.HTML(value=initial_result_html)
                prob_output = gr.Label(
                    num_top_classes=3,
                    label="Distribusi Probabilitas",
                    visible=False,
                )
                gr.HTML(
                    value=(
                        '<p class="qf-card-footer-note">'
                        "Panduan ini membantu memaksimalkan masa simpan bahan segar di rumah."
                        "</p>"
                    )
                )

        gr.HTML(value=render_disclaimer_html())

        analyze_btn.click(
            fn=_handle_analyze,
            inputs=[
                image_input,
                produce_dropdown,
                prev_summary_state,
                prev_fun_fact_state,
            ],
            outputs=[
                prob_output,
                result_html,
                prev_summary_state,
                prev_fun_fact_state,
            ],
        )

        clear_btn.click(
            fn=_handle_clear,
            inputs=[],
            outputs=[
                image_input,
                prob_output,
                result_html,
                prev_summary_state,
                prev_fun_fact_state,
            ],
        )

    return blocks


def build_eco_theme() -> gr.themes.Soft:
    """Membangun tema Soft yang memaksa tampilan terang Eco-Natural termasuk *_dark."""
    return gr.themes.Soft(
        primary_hue="green",
        neutral_hue="slate",
        font=[gr.themes.GoogleFont("Plus Jakarta Sans"), "sans-serif"],
        font_mono=[gr.themes.GoogleFont("Source Code Pro"), "monospace"],
    ).set(
        body_background_fill="#F6F9F7",
        body_background_fill_dark="#F6F9F7",
        body_text_color="#14261C",
        body_text_color_dark="#14261C",
        body_text_color_subdued="#475569",
        body_text_color_subdued_dark="#475569",
        background_fill_primary="#FFFFFF",
        background_fill_primary_dark="#FFFFFF",
        background_fill_secondary="#F8FAF9",
        background_fill_secondary_dark="#F8FAF9",
        border_color_primary="#D1E7DD",
        border_color_primary_dark="#D1E7DD",
        border_color_accent="#15803D",
        border_color_accent_dark="#15803D",
        border_color_accent_subdued="#D1E7DD",
        border_color_accent_subdued_dark="#D1E7DD",
        color_accent="#15803D",
        color_accent_soft="#DCFCE7",
        color_accent_soft_dark="#DCFCE7",
        block_background_fill="#FFFFFF",
        block_background_fill_dark="#FFFFFF",
        block_border_color="#D1E7DD",
        block_border_color_dark="#D1E7DD",
        block_label_background_fill="#F8FAF9",
        block_label_background_fill_dark="#F8FAF9",
        block_label_border_color="#D1E7DD",
        block_label_border_color_dark="#D1E7DD",
        block_label_text_color="#14261C",
        block_label_text_color_dark="#14261C",
        block_title_text_color="#14261C",
        block_title_text_color_dark="#14261C",
        block_info_text_color="#475569",
        block_info_text_color_dark="#475569",
        panel_background_fill="#FFFFFF",
        panel_background_fill_dark="#FFFFFF",
        panel_border_color="#D1E7DD",
        panel_border_color_dark="#D1E7DD",
        input_background_fill="#F8FAF9",
        input_background_fill_dark="#F8FAF9",
        input_background_fill_hover="#EFF5F1",
        input_background_fill_hover_dark="#EFF5F1",
        input_background_fill_focus="#FFFFFF",
        input_background_fill_focus_dark="#FFFFFF",
        input_border_color="#D1E7DD",
        input_border_color_dark="#D1E7DD",
        input_border_color_hover="#86EFAC",
        input_border_color_hover_dark="#86EFAC",
        input_border_color_focus="#15803D",
        input_border_color_focus_dark="#15803D",
        input_placeholder_color="#64748B",
        input_placeholder_color_dark="#64748B",
        button_primary_background_fill="#15803D",
        button_primary_background_fill_dark="#15803D",
        button_primary_background_fill_hover="#16A34A",
        button_primary_background_fill_hover_dark="#16A34A",
        button_primary_border_color="#15803D",
        button_primary_border_color_dark="#15803D",
        button_primary_border_color_hover="#16A34A",
        button_primary_border_color_hover_dark="#16A34A",
        button_primary_text_color="#FFFFFF",
        button_primary_text_color_dark="#FFFFFF",
        button_primary_text_color_hover="#FFFFFF",
        button_primary_text_color_hover_dark="#FFFFFF",
        button_secondary_background_fill="#FFFFFF",
        button_secondary_background_fill_dark="#FFFFFF",
        button_secondary_background_fill_hover="#F8FAF9",
        button_secondary_background_fill_hover_dark="#F8FAF9",
        button_secondary_border_color="#D1E7DD",
        button_secondary_border_color_dark="#D1E7DD",
        button_secondary_border_color_hover="#A7F3D0",
        button_secondary_border_color_hover_dark="#A7F3D0",
        button_secondary_text_color="#14261C",
        button_secondary_text_color_dark="#14261C",
        button_secondary_text_color_hover="#14261C",
        button_secondary_text_color_hover_dark="#14261C",
        stat_background_fill="#16A34A",
        stat_background_fill_dark="#16A34A",
    )


demo = build_demo()

if __name__ == "__main__":
    demo.launch(theme=build_eco_theme(), css=CUSTOM_CSS)
