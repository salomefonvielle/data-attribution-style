import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.metrics import (average_precision, cosine_similarity, mean_average_precision,
                         painter_confusion, recall_at_k)


def test_recall_full_and_partial():
    # 2 queries, 4 candidates; query 0 has positives {0, 1}, query 1 has {3}
    sim = np.array([[0.9, 0.8, 0.1, 0.2],
                    [0.1, 0.9, 0.3, 0.2]])
    positives = [{0, 1}, {3}]
    assert recall_at_k(sim, positives, k=2) == 0.5      # query 0: 1.0; query 1: 0.0
    assert recall_at_k(sim, positives, k=4) == 1.0


def test_average_precision():
    scores = np.array([0.9, 0.8, 0.7, 0.6])
    assert average_precision(scores, {0}) == 1.0
    assert average_precision(scores, {1}) == 0.5        # positive at rank 2
    assert np.isclose(average_precision(scores, {0, 2}), (1 + 2 / 3) / 2)


def test_map_and_cosine():
    q = np.array([[1.0, 0.0], [0.0, 1.0]])
    c = np.array([[2.0, 0.0], [0.0, 3.0], [1.0, 1.0]])
    sim = cosine_similarity(q, c)
    assert np.allclose(np.diag(sim[:, :2]), 1.0)
    assert mean_average_precision(sim, [{0}, {1}]) == 1.0


def test_painter_confusion():
    sim = np.array([[0.9, 0.1], [0.8, 0.2]])            # both queries point to candidate 0
    conf = painter_confusion(sim, np.array(["monet", "sisley"]), np.array(["monet", "sisley"]),
                             ["monet", "sisley"])
    assert np.allclose(conf, [[1, 0], [1, 0]])          # Sisley mistaken for Monet
