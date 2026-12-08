"""Unit dan integration test untuk paket modular QualiFresh."""

from __future__ import annotations

import io
import random
import unittest
from pathlib import Path

import numpy as np
from PIL import Image

from qualifresh.config import (
    CATEGORIES,
    FALLBACK_PRODUCE_KEY,
    IMG_SIZE,
    MODEL_PATH,
    STATUS_META,
)
from qualifresh.inference import load_model, predict_condition, prepare_image, preprocess_image
from qualifresh.knowledge_base import PRODUCE_KNOWLEDGE, get_produce_info, get_produce_options
from qualifresh.recommendations import build_recommendation, pick_random_variant


class _DummyModel:
    """Mock model sederhana untuk menguji alur inferensi tanpa beban model berat."""

    def __init__(self, probs: list[float]) -> None:
        self._probs = np.array([probs], dtype=np.float32)

    def predict(self, batch: np.ndarray, verbose: int = 0) -> np.ndarray:
        assert batch.shape == (1, *IMG_SIZE, 3)
        return self._probs


class QualiFreshUnitTests(unittest.TestCase):
    """Menguji konfigurasi, knowledge base, rekomendasi, dan pipeline gambar."""

    def test_model_path_points_to_expected_location(self) -> None:
        expected = Path(__file__).resolve().parent.parent / "model" / "qualifresh.keras"
        self.assertEqual(MODEL_PATH, expected)

    def test_knowledge_base_has_required_produce_and_fields(self) -> None:
        required_items = {"Apel", "Pisang", "Tomat", "Bayam", FALLBACK_PRODUCE_KEY}
        self.assertTrue(required_items.issubset(set(PRODUCE_KNOWLEDGE.keys())))

        for produce in get_produce_options():
            entry = get_produce_info(produce)
            self.assertEqual(set(entry["storage_days"].keys()), set(CATEGORIES))
            self.assertEqual(set(entry["storage_locations"].keys()), set(CATEGORIES))
            self.assertEqual(entry["storage_days"]["Poor"], "0 hari")
            # Pastikan estimasi lama simpan ringkas tanpa keterangan lokasi di dalamnya.
            for duration in entry["storage_days"].values():
                self.assertNotIn("(", duration)
            self.assertTrue(entry["storage_tip"])
            self.assertGreaterEqual(len(entry["fun_facts"]), 4)

        for status in CATEGORIES:
            self.assertGreaterEqual(len(STATUS_META[status].summaries), 4)

    def test_recommendations_cover_all_produce_and_statuses(self) -> None:
        rng = random.Random(42)
        for produce in get_produce_options():
            for status in CATEGORIES:
                rec = build_recommendation(produce, status, rng=rng)
                self.assertEqual(rec.produce_name, produce)
                self.assertEqual(rec.status, status)
                self.assertIn(rec.status_summary, STATUS_META[status].summaries)
                self.assertTrue(rec.storage_location)
                self.assertTrue(rec.action_advice)
                self.assertTrue(rec.storage_tip)
                self.assertIn(rec.fun_fact, get_produce_info(produce)["fun_facts"])

        fallback_rec = build_recommendation("Buah Tidak Dikenal", "Poor", rng=rng)
        self.assertEqual(fallback_rec.storage_days, "0 hari")

    def test_pick_random_variant_avoids_immediate_repeat(self) -> None:
        options = ["A", "B", "C"]
        rng = random.Random(7)
        prev = "A"
        for _ in range(10):
            chosen = pick_random_variant(options, previous=prev, rng=rng)
            self.assertNotEqual(chosen, prev)
            prev = chosen

    def test_prepare_and_preprocess_image_scales(self) -> None:
        rgb_image = Image.new("RGBA", (320, 240), color=(255, 128, 0, 255))
        buffer = io.BytesIO()
        rgb_image.save(buffer, format="PNG")
        buffer.seek(0)

        prepared = prepare_image(buffer)
        self.assertEqual(prepared.mode, "RGB")

        raw_batch = preprocess_image(prepared, use_mobilenet_preprocess=False)
        self.assertEqual(raw_batch.shape, (1, 224, 224, 3))
        self.assertGreater(float(raw_batch.max()), 1.0)

        scaled_batch = preprocess_image(prepared, use_mobilenet_preprocess=True)
        self.assertEqual(scaled_batch.shape, (1, 224, 224, 3))
        self.assertLessEqual(float(scaled_batch.max()), 1.0)
        self.assertGreaterEqual(float(scaled_batch.min()), -1.0)

    def test_predict_condition_with_dummy_model(self) -> None:
        image = Image.new("RGB", (224, 224), color=(50, 180, 50))
        result = predict_condition(
            model=_DummyModel([0.85, 0.10, 0.05]),
            image=image,
            file_signature="sample.jpg:123:abc",
        )
        self.assertEqual(result.status, "Fresh")
        self.assertAlmostEqual(result.confidence, 85.0, places=2)
        self.assertEqual(result.file_signature, "sample.jpg:123:abc")
        self.assertEqual(set(result.probabilities.keys()), set(CATEGORIES))


class QualiFreshGradioAppTests(unittest.TestCase):
    """Smoke dan integration test antarmuka Gradio QualiFresh."""

    def test_demo_initializes_without_eager_tensorflow_import(self) -> None:
        import sys
        import gradio as gr
        import app

        self.assertNotIn("tensorflow", sys.modules)
        self.assertIsInstance(app.demo, gr.Blocks)
        self.assertIsNone(app.MODEL_LOAD_ERROR)

        # Pastikan cache pemuatan model bekerja saat dipanggil secara lazy.
        loaded_first = load_model(str(MODEL_PATH))
        loaded_second = load_model(str(MODEL_PATH))
        self.assertIs(loaded_first, loaded_second)

        component_labels = [
            getattr(comp, "label", None) for comp in app.demo.blocks.values()
        ]
        self.assertNotIn("Contoh Foto Bahan", component_labels)
        button_values = [
            getattr(comp, "value", None)
            for comp in app.demo.blocks.values()
            if isinstance(comp, gr.Button)
        ]
        self.assertIn("Analisis", button_values)
        self.assertIn("Hapus", button_values)

        theme = app.build_eco_theme()
        self.assertEqual(theme.body_background_fill, "#F6F9F7")
        self.assertEqual(theme.body_background_fill_dark, "#F6F9F7")
        self.assertEqual(theme.block_background_fill, "#FFFFFF")
        self.assertEqual(theme.block_background_fill_dark, "#FFFFFF")
        self.assertEqual(theme.body_text_color, "#14261C")
        self.assertEqual(theme.body_text_color_dark, "#14261C")

    def test_run_analysis_requires_image(self) -> None:
        import app

        prob_update, html, prev_sum, prev_fact = app.run_analysis(
            None,
            "Apel",
            "sum-lama",
            "fact-lama",
            model=_DummyModel([0.8, 0.1, 0.1]),
            model_error=None,
        )
        self.assertFalse(prob_update["visible"])
        self.assertIn("Unggah atau ambil foto bahan", html)
        self.assertEqual(prev_sum, "sum-lama")
        self.assertEqual(prev_fact, "fact-lama")

    def test_run_analysis_and_clear_with_dummy_model(self) -> None:
        import app

        image = Image.new("RGB", (300, 300), color=(40, 190, 60))
        prob_update, html, new_sum, new_fact = app.run_analysis(
            image,
            "Apel",
            None,
            None,
            model=_DummyModel([0.85, 0.10, 0.05]),
            model_error=None,
        )
        self.assertTrue(prob_update["visible"])
        probs = prob_update["value"]
        self.assertAlmostEqual(probs["Fresh"], 0.85, places=4)
        self.assertIn("85.0%", html)
        self.assertIn("14–28 hari", html)
        self.assertIn("Fakta singkat:", html)
        self.assertTrue(new_sum)
        self.assertTrue(new_fact)

        cleared = app._handle_clear()
        self.assertIsNone(cleared[0])
        self.assertFalse(cleared[1]["visible"])
        self.assertIn("Belum ada hasil analisis", cleared[2])
        self.assertIsNone(cleared[3])
        self.assertIsNone(cleared[4])


if __name__ == "__main__":
    unittest.main()
