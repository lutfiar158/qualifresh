"""Styling CSS terpusat berbasis Design System Stitch 'QualiFresh Eco-Natural' (selalu terang)."""

from __future__ import annotations

CUSTOM_CSS = """
:root,
.dark {
    color-scheme: light !important;
    --qf-bg: #F6F9F7;
    --qf-card: #FFFFFF;
    --qf-surface-low: #F8FAF9;
    --qf-surface-high: #E6EFE9;
    --qf-text: #14261C;
    --qf-text-muted: #475569;
    --qf-outline: #D1E7DD;
    --qf-outline-subtle: #E2E8F0;
    --qf-primary: #15803D;
    --qf-primary-hover: #16A34A;
    --qf-primary-container: #DCFCE7;
    --qf-on-primary-container: #14532D;
    --qf-fresh: #16A34A;
    --qf-fresh-bg: #DCFCE7;
    --qf-fresh-text: #14532D;
    --qf-moderate: #D97706;
    --qf-moderate-bg: #FEF3C7;
    --qf-moderate-text: #78350F;
    --qf-poor: #DC2626;
    --qf-poor-bg: #FEE2E2;
    --qf-poor-text: #7F1D1D;
    --qf-shadow: 0 1px 3px rgba(21, 128, 61, 0.04), 0 4px 16px rgba(15, 23, 42, 0.03);

    --body-background-fill: #F6F9F7 !important;
    --body-text-color: #14261C !important;
    --body-text-color-subdued: #475569 !important;
    --background-fill-primary: #FFFFFF !important;
    --background-fill-secondary: #F8FAF9 !important;
    --block-background-fill: #FFFFFF !important;
    --block-border-color: #D1E7DD !important;
    --block-label-background-fill: #F8FAF9 !important;
    --block-label-border-color: #D1E7DD !important;
    --block-label-text-color: #14261C !important;
    --block-title-text-color: #14261C !important;
    --border-color-primary: #D1E7DD !important;
    --input-background-fill: #F8FAF9 !important;
    --input-border-color: #D1E7DD !important;
    --panel-background-fill: #FFFFFF !important;
    --panel-border-color: #D1E7DD !important;
}

html,
body,
.dark body,
.gradio-container,
.dark .gradio-container {
    color-scheme: light !important;
    background-color: #F6F9F7 !important;
    color: #14261C !important;
    font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif !important;
}

.gradio-container,
.dark .gradio-container {
    max-width: 1080px !important;
    margin: 0 auto !important;
    padding: 28px 20px 36px 20px !important;
}

.dark .gradio-container * {
    --body-background-fill: #F6F9F7;
    --body-text-color: #14261C;
    --background-fill-primary: #FFFFFF;
    --background-fill-secondary: #F8FAF9;
    --block-background-fill: #FFFFFF;
    --block-border-color: #D1E7DD;
    --border-color-primary: #D1E7DD;
    --input-background-fill: #F8FAF9;
    --input-border-color: #D1E7DD;
}

/* Header Ringkas */
.qf-header {
    display: flex;
    align-items: center;
    gap: 16px;
    padding-bottom: 6px;
}

.qf-brand-badge {
    width: 44px;
    height: 44px;
    flex-shrink: 0;
    border-radius: 12px;
    background-color: var(--qf-primary-container);
    border: 1px solid var(--qf-outline);
    color: var(--qf-primary);
    display: flex;
    align-items: center;
    justify-content: center;
}

.qf-header-title {
    font-size: 28px;
    font-weight: 700;
    line-height: 36px;
    letter-spacing: -0.4px;
    color: #14261C;
    margin: 0;
}

.qf-header-sub {
    font-size: 15px;
    font-weight: 400;
    line-height: 24px;
    color: var(--qf-text-muted);
    margin: 2px 0 0 0;
}

/* Main 2-Column Cards */
.qf-workspace-row {
    gap: 24px !important;
    align-items: stretch !important;
}

.qf-panel-card,
.dark .qf-panel-card {
    background-color: #FFFFFF !important;
    border: 1px solid #D1E7DD !important;
    border-radius: 16px !important;
    padding: 24px !important;
    box-shadow: var(--qf-shadow) !important;
    color: #14261C !important;
    gap: 16px !important;
}

.qf-card-head-title {
    font-size: 20px;
    font-weight: 700;
    line-height: 28px;
    letter-spacing: -0.2px;
    color: #14261C;
    margin: 0;
}

.qf-card-head-sub {
    font-size: 13px;
    font-weight: 400;
    line-height: 20px;
    color: var(--qf-text-muted);
    margin: 2px 0 0 0;
}

/* Form Controls inside Left Card */
.qf-panel-card .wrap,
.qf-panel-card .image-container,
.qf-panel-card select,
.qf-panel-card input[type="text"],
.dark .qf-panel-card .wrap,
.dark .qf-panel-card .image-container,
.dark .qf-panel-card select,
.dark .qf-panel-card input[type="text"] {
    background-color: #F8FAF9 !important;
    border-color: #D1E7DD !important;
    color: #14261C !important;
    border-radius: 10px !important;
}

.qf-panel-card label span,
.dark .qf-panel-card label span {
    color: #14261C !important;
}

/* Primary & Secondary Action Buttons */
.qf-btn-primary button,
.dark .qf-btn-primary button,
button.qf-btn-primary {
    background-color: #15803D !important;
    border: 1px solid #15803D !important;
    color: #FFFFFF !important;
    border-radius: 8px !important;
    font-weight: 600 !important;
    font-size: 14px !important;
    padding: 10px 20px !important;
    transition: background-color 150ms ease-out, border-color 150ms ease-out !important;
}

.qf-btn-primary button:hover,
.dark .qf-btn-primary button:hover,
button.qf-btn-primary:hover {
    background-color: #16A34A !important;
    border-color: #16A34A !important;
}

.qf-btn-secondary button,
.dark .qf-btn-secondary button,
button.qf-btn-secondary {
    background-color: #FFFFFF !important;
    border: 1px solid #D1E7DD !important;
    color: #14261C !important;
    border-radius: 8px !important;
    font-weight: 600 !important;
    font-size: 14px !important;
    padding: 10px 20px !important;
    transition: background-color 150ms ease-out, color 150ms ease-out !important;
}

.qf-btn-secondary button:hover,
.dark .qf-btn-secondary button:hover,
button.qf-btn-secondary:hover {
    background-color: #F8FAF9 !important;
    color: #14261C !important;
}

/* Right Card: Empty State */
.qf-empty-box {
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    text-align: center;
    padding: 44px 20px;
    gap: 14px;
    border-radius: 12px;
    background-color: #F8FAF9;
    border: 1px solid #D1E7DD;
    min-height: 310px;
}

.qf-empty-icon {
    width: 48px;
    height: 48px;
    border-radius: 9999px;
    background-color: #FFFFFF;
    border: 1px solid #D1E7DD;
    color: #15803D;
    display: flex;
    align-items: center;
    justify-content: center;
}

.qf-empty-title {
    font-size: 15px;
    font-weight: 600;
    color: #14261C;
    margin: 0;
}

.qf-empty-desc {
    font-size: 13px;
    line-height: 20px;
    color: var(--qf-text-muted);
    max-width: 300px;
    margin: 0;
}

/* Right Card: Result Content */
.qf-result-stack {
    display: flex;
    flex-direction: column;
    gap: 14px;
    animation: qfFadeIn 250ms cubic-bezier(0.2, 0, 0, 1);
}

@keyframes qfFadeIn {
    from { opacity: 0; transform: translateY(4px); }
    to { opacity: 1; transform: translateY(0); }
}

.qf-status-row {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    padding: 14px 16px;
    border-radius: 12px;
    background-color: #F8FAF9;
    border: 1px solid #D1E7DD;
}

.qf-status-left {
    display: flex;
    align-items: center;
    gap: 10px;
    flex-wrap: wrap;
}

.qf-pill-badge {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    padding: 4px 12px;
    border-radius: 9999px;
    font-size: 13px;
    font-weight: 600;
    line-height: 20px;
}

.qf-pill-fresh {
    background-color: var(--qf-fresh-bg);
    color: var(--qf-fresh-text);
}

.qf-pill-moderate {
    background-color: var(--qf-moderate-bg);
    color: var(--qf-moderate-text);
}

.qf-pill-poor {
    background-color: var(--qf-poor-bg);
    color: var(--qf-poor-text);
}

.qf-produce-title {
    font-size: 14px;
    font-weight: 600;
    color: #14261C;
}

.qf-confidence-wrap {
    display: flex;
    align-items: center;
    gap: 6px;
}

.qf-confidence-label {
    font-size: 13px;
    color: var(--qf-text-muted);
}

.qf-confidence-value {
    font-family: 'Source Code Pro', ui-monospace, SFMono-Regular, monospace;
    font-size: 14px;
    font-weight: 600;
    font-variant-numeric: tabular-nums;
    color: #14261C;
}

.qf-summary-note {
    font-size: 13px;
    line-height: 20px;
    color: var(--qf-text-muted);
    margin: 0;
    padding: 0 2px;
}

.qf-tile-grid {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 10px;
}

.qf-tile {
    padding: 14px 16px;
    border-radius: 12px;
    background-color: #F8FAF9;
    border: 1px solid #D1E7DD;
    display: flex;
    flex-direction: column;
    gap: 4px;
}

.qf-tile-head {
    display: flex;
    align-items: center;
    gap: 6px;
    color: #15803D;
}

.qf-tile-label {
    font-size: 12px;
    font-weight: 500;
    color: var(--qf-text-muted);
}

.qf-tile-value {
    font-size: 14px;
    font-weight: 600;
    line-height: 20px;
    color: #14261C;
    margin: 0;
}

.qf-advice-text {
    font-size: 13px;
    line-height: 20px;
    color: #14261C;
    margin: 2px 0 0 0;
}

.qf-tip-divider {
    margin-top: 6px;
    padding-top: 8px;
    border-top: 1px dashed #D1E7DD;
    font-size: 12.5px;
    line-height: 19px;
    color: var(--qf-text-muted);
}

.qf-funfact-tile {
    padding: 14px 16px;
    border-radius: 12px;
    background-color: rgba(220, 252, 231, 0.55);
    border: 1px solid #D1E7DD;
    display: flex;
    align-items: flex-start;
    gap: 10px;
}

.qf-funfact-icon {
    color: #15803D;
    flex-shrink: 0;
    margin-top: 2px;
}

.qf-funfact-text {
    font-size: 13px;
    line-height: 20px;
    color: #14532D;
    margin: 0;
}

.qf-error-tile {
    padding: 14px 16px;
    border-radius: 12px;
    background-color: var(--qf-poor-bg);
    border: 1px solid rgba(220, 38, 38, 0.35);
    color: var(--qf-poor-text);
    font-size: 13.5px;
    line-height: 20px;
    display: flex;
    align-items: center;
    gap: 10px;
}

.qf-card-footer-note {
    font-size: 12.5px;
    line-height: 18px;
    color: var(--qf-text-muted);
    margin: 4px 0 0 0;
}

/* Compact Disclaimer Bar */
.qf-disclaimer-bar {
    width: 100%;
    border-radius: 10px;
    background-color: #F8FAF9;
    border: 1px solid #D1E7DD;
    padding: 7px 14px;
    display: flex;
    align-items: center;
    gap: 8px;
    margin-top: 2px;
}

.qf-disclaimer-icon {
    color: var(--qf-text-muted);
    flex-shrink: 0;
    display: flex;
    align-items: center;
}

.qf-disclaimer-text {
    font-size: 12px;
    line-height: 17px;
    color: var(--qf-text-muted);
    margin: 0;
}

@media (max-width: 640px) {
    .qf-header {
        flex-direction: column;
        align-items: flex-start;
        gap: 10px;
    }
    .qf-tile-grid {
        grid-template-columns: 1fr;
    }
    .qf-panel-card,
    .dark .qf-panel-card {
        padding: 18px !important;
    }
}
"""
