"""Pembentuk komponen HTML & data tampilan berbasis desain Eco-Natural Stitch."""

from __future__ import annotations

from html import escape

from qualifresh.config import CATEGORIES
from qualifresh.inference import PredictionResult
from qualifresh.recommendations import Recommendation

_COMPACT_DISCLAIMER = (
    "Hasil klasifikasi visual merupakan indikasi awal, bukan jaminan keamanan pangan—"
    "selalu cek aroma, tekstur, dan tanda pembusukan sebelum dikonsumsi."
)

_ICON_ECO = (
    '<svg width="22" height="22" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">'
    '<path d="M17 8C8 10 5.9 16.17 3.82 21.34L5.71 22l1-2.3A4.49 4.49 0 0 0 8 20'
    'C19 20 22 3 22 3c-1 2-8 2.25-13 3.25S2 11.5 2 13.5s1.75 3.75 1.75 3.75'
    'C7 8 17 8 17 8Z"/></svg>'
)
_ICON_CHECK = (
    '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    'stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<circle cx="12" cy="12" r="10"/><path d="m9 12 2 2 4-4"/></svg>'
)
_ICON_CLOCK = (
    '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg>'
)
_ICON_WARNING = (
    '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    'stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<path d="m21.73 18-8-14a2 2 0 0 0-3.48 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.73-3Z"/>'
    '<line x1="12" y1="9" x2="12" y2="13"/><line x1="12" y1="17" x2="12.01" y2="17"/></svg>'
)
_ICON_KITCHEN = (
    '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<rect x="5" y="2" width="14" height="20" rx="2"/><line x1="5" y1="10" x2="19" y2="10"/>'
    '<line x1="9" y1="6" x2="9" y2="6.01"/><line x1="9" y1="14" x2="9" y2="17"/></svg>'
)
_ICON_TIPS = (
    '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<path d="M15 14c.2-1 .7-1.7 1.5-2.5 1-.9 1.5-2.2 1.5-3.5A6 6 0 0 0 6 8'
    'c0 1 .2 2.2 1.5 3.5.7.7 1.3 1.5 1.5 2.5"/><path d="M9 18h6"/><path d="M10 22h4"/></svg>'
)
_ICON_PRODUCE = (
    '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    'stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<path d="M12 20.94c1.5 0 2.75 1.06 4 1.06 3 0 6-8 6-12.22A4.91 4.91 0 0 0 17 5'
    'c-2.22 0-4 1.44-5 2-1-.56-2.78-2-5-2a4.9 4.9 0 0 0-5 4.78C2 14 5 22 8 22'
    'c1.25 0 2.5-1.06 4-1.06Z"/><path d="M10 2c1 .5 2 2 2 5"/></svg>'
)
_ICON_INFO = (
    '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<circle cx="12" cy="12" r="10"/><path d="M12 16v-4"/><path d="M12 8h.01"/></svg>'
)

_STATUS_BADGE_MAP: dict[str, tuple[str, str]] = {
    "Fresh": (_ICON_CHECK, "qf-pill-fresh"),
    "Moderate": (_ICON_CLOCK, "qf-pill-moderate"),
    "Poor": (_ICON_WARNING, "qf-pill-poor"),
}


def render_hero_html() -> str:
    """Mengembalikan HTML header ringkas sesuai desain Eco-Natural QualiFresh."""
    return f"""
    <header class="qf-header">
        <div class="qf-brand-badge">{_ICON_ECO}</div>
        <div>
            <h1 class="qf-header-title">QualiFresh</h1>
            <p class="qf-header-sub">
                Evaluasi kesegaran visual buah dan sayuran serta dapatkan panduan penyimpanan
                untuk mengurangi <em>food waste</em>.
            </p>
        </div>
    </header>
    """


def render_card_header_html(title: str, subtitle: str) -> str:
    """Mengembalikan header ringkas untuk kartu kolom kiri dan kanan."""
    return f"""
    <div>
        <h2 class="qf-card-head-title">{escape(title)}</h2>
        <p class="qf-card-head-sub">{escape(subtitle)}</p>
    </div>
    """


def render_disclaimer_html() -> str:
    """Mengembalikan infobox disclaimer tipis (1–2 baris) di bagian bawah."""
    return f"""
    <aside role="note" aria-label="Batasan klaim analisis visual" class="qf-disclaimer-bar">
        <span class="qf-disclaimer-icon">{_ICON_INFO}</span>
        <p class="qf-disclaimer-text">{escape(_COMPACT_DISCLAIMER)}</p>
    </aside>
    """


def render_empty_result_html() -> str:
    """Mengembalikan tampilan state awal kosong sebelum analisis dijalankan."""
    return f"""
    <div class="qf-empty-box">
        <div class="qf-empty-icon">{_ICON_PRODUCE}</div>
        <div>
            <p class="qf-empty-title">Belum ada hasil analisis</p>
            <p class="qf-empty-desc">
                Unggah foto dan pilih jenis bahan di sebelah kiri, lalu tekan tombol Analisis.
            </p>
        </div>
    </div>
    """


def render_error_html(message: str) -> str:
    """Mengembalikan banner peringatan/kesalahan input dalam format Eco-Natural."""
    return f"""
    <div class="qf-error-tile" role="alert">
        {_ICON_WARNING}
        <span>{escape(message)}</span>
    </div>
    """


def render_result_html(
    prediction: PredictionResult, recommendation: Recommendation
) -> str:
    """Merender status badge, confidence, estimasi simpan, rekomendasi, dan fun fact."""
    badge_icon, badge_css = _STATUS_BADGE_MAP.get(
        prediction.status, (_ICON_CLOCK, "qf-pill-moderate")
    )

    return f"""
    <div class="qf-result-stack">
        <div class="qf-status-row">
            <div class="qf-status-left">
                <span role="status" class="qf-pill-badge {badge_css}">
                    {badge_icon}
                    <span>{escape(prediction.status)}</span>
                </span>
                <span class="qf-produce-title">{escape(recommendation.produce_label)}</span>
            </div>
            <div class="qf-confidence-wrap">
                <span class="qf-confidence-label">Confidence</span>
                <span class="qf-confidence-value">{prediction.confidence:.1f}%</span>
            </div>
        </div>

        <p class="qf-summary-note">{escape(recommendation.status_summary)}</p>

        <div class="qf-tile-grid">
            <div class="qf-tile">
                <div class="qf-tile-head">
                    {_ICON_CLOCK}
                    <span class="qf-tile-label">Estimasi Lama Simpan</span>
                </div>
                <p class="qf-tile-value">{escape(recommendation.storage_days)}</p>
            </div>

            <div class="qf-tile">
                <div class="qf-tile-head">
                    {_ICON_KITCHEN}
                    <span class="qf-tile-label">Lokasi Penyimpanan</span>
                </div>
                <p class="qf-tile-value">{escape(recommendation.storage_location)}</p>
            </div>
        </div>

        <div class="qf-tile">
            <div class="qf-tile-head">
                {_ICON_TIPS}
                <span class="qf-tile-label">Rekomendasi Penanganan</span>
            </div>
            <p class="qf-advice-text">{escape(recommendation.action_advice)}</p>
            <p class="qf-tip-divider">
                <strong>Tips simpan:</strong> {escape(recommendation.storage_tip)}
            </p>
        </div>

        <div class="qf-funfact-tile">
            <span class="qf-funfact-icon">{_ICON_TIPS}</span>
            <p class="qf-funfact-text">
                <strong>Fakta singkat:</strong> {escape(recommendation.fun_fact)}
            </p>
        </div>
    </div>
    """


def format_label_probabilities(prediction: PredictionResult) -> dict[str, float]:
    """Mengonversi probabilitas hasil prediksi ke format kamus untuk gr.Label."""
    return {
        category: float(prediction.probabilities.get(category, 0.0))
        for category in CATEGORIES
    }
