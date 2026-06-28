def rank_candidates(candidates):

    sorted_candidates = sorted(
        candidates,
        key=lambda x: x["final_score"],
        reverse=True
    )

    for index, candidate in enumerate(
        sorted_candidates,
        start=1
    ):
        candidate["rank"] = index

    return sorted_candidates