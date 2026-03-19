def calculate_trust_score(author_credibility, citation_count, domain_authority, recency, medical_disclaimer):
    """
    Calculate trust score based on weighted factors
    """

    score = (
        0.25 * author_credibility +
        0.20 * citation_count +
        0.20 * domain_authority +
        0.20 * recency +
        0.15 * medical_disclaimer
    )

    return round(score, 2)

# Example usage
if __name__ == "__main__":
    example_score = calculate_trust_score(0.8, 0.6, 0.7, 0.9, 0.5)
    print("Example Trust Score:", example_score)