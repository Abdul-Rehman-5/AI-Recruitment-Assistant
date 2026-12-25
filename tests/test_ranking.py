from backend.services.ranking import rank_candidates


def test_highest_score_comes_first():
    ranked = rank_candidates([
        {"name": "Ahmed", "final_score": 92},
        {"name": "Ali", "final_score": 78},
        {"name": "Sara", "final_score": 88}
    ])

    assert [(c["rank"], c["name"]) for c in ranked] == [(1, "Ahmed"), (2, "Sara"), (3, "Ali")]
