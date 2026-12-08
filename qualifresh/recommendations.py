"""Logika penyusunan rekomendasi penanganan berbasis bahan dan kondisi visual."""

from __future__ import annotations

import random
from collections.abc import Sequence
from dataclasses import dataclass

from qualifresh.config import FALLBACK_PRODUCE_KEY, STATUS_META
from qualifresh.knowledge_base import PRODUCE_KNOWLEDGE, get_produce_info


@dataclass(frozen=True)
class Recommendation:
    """Representasi terstruktur rekomendasi penanganan dan edukasi bahan pangan."""

    produce_name: str
    produce_label: str
    category: str
    status: str
    status_label: str
    status_summary: str
    storage_days: str
    storage_location: str
    action_advice: str
    storage_tip: str
    fun_fact: str


def pick_random_variant(
    options: Sequence[str],
    previous: str | None = None,
    rng: random.Random | None = None,
) -> str:
    """Memilih satu teks secara acak dan menghindari pengulangan berturut-turut bila memungkinkan."""
    if not options:
        return ""
    chooser = rng if rng is not None else random
    candidates = [item for item in options if item != previous] if len(options) > 1 else list(options)
    return chooser.choice(candidates or list(options))


def build_recommendation(
    produce_name: str,
    status: str,
    previous_summary: str | None = None,
    previous_fun_fact: str | None = None,
    rng: random.Random | None = None,
) -> Recommendation:
    """Menyusun rekomendasi penanganan berdasarkan jenis bahan pangan dan status prediksi."""
    produce_info = get_produce_info(produce_name)
    fallback_info = PRODUCE_KNOWLEDGE[FALLBACK_PRODUCE_KEY]
    status_meta = STATUS_META.get(status, STATUS_META["Moderate"])

    storage_days = produce_info["storage_days"].get(status, "0 hari")
    storage_location = produce_info["storage_locations"].get(
        status, fallback_info["storage_locations"].get(status, "-")
    )
    action_advice = produce_info["actions"].get(
        status, fallback_info["actions"].get(status, fallback_info["actions"]["Moderate"])
    )

    status_summary = pick_random_variant(
        status_meta.summaries, previous=previous_summary, rng=rng
    )
    fun_fact = pick_random_variant(
        produce_info["fun_facts"], previous=previous_fun_fact, rng=rng
    )

    return Recommendation(
        produce_name=produce_name,
        produce_label=f"{produce_info['icon']} {produce_name}",
        category=produce_info["category"],
        status=status,
        status_label=status_meta.label_id,
        status_summary=status_summary,
        storage_days=storage_days,
        storage_location=storage_location,
        action_advice=action_advice,
        storage_tip=produce_info["storage_tip"],
        fun_fact=fun_fact,
    )
