def calculate_risk(url, bloom_hit, trie_hit):
    score = 0

    if bloom_hit:
        score += 50

    if trie_hit:
        score += 30

    if len(url) > 30:
        score += 20

    return score
