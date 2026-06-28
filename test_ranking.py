from backend.services.ranking import rank_candidates

candidates = [
    {
        "name": "Ahmed",
        "final_score": 92
    },
    {
        "name": "Ali",
        "final_score": 78
    },
    {
        "name": "Sara",
        "final_score": 88
    }
]

result = rank_candidates(candidates)

for candidate in result:
    print(candidate)