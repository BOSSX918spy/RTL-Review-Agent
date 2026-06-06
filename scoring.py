def calculate_score(findings):

    score = 100

    for f in findings:

        score -= f.get(
            "score_penalty",
            5
        )

    return max(score, 0)