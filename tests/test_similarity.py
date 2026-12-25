import pytest

from backend.services.similarity import calculate_similarity


@pytest.mark.parametrize("other, score", [([2.0, 0.0], 100), ([0.0, 1.0], 0)])
def test_similarity_is_a_percentage(other, score):
    assert calculate_similarity([1.0, 0.0], other) == pytest.approx(score)
