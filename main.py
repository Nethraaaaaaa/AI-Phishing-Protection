from bloom_filter import BloomFilter
from trie import Trie
from risk_scoring import calculate_risk

# Initialize
bloom = BloomFilter()
trie = Trie()

# Load known phishing URLs
with open("dataset/phishing_urls.txt", "r") as f:
    for line in f:
        url = line.strip()
        bloom.add(url)
        trie.insert(url)

print("🔐 AI Phishing Protection Tool 🔐")

while True:
    user_url = input("\nEnter a URL (or type exit): ").strip()

    if user_url.lower() == "exit":
        print("Exiting...")
        break

    bloom_hit = bloom.check(user_url)
    trie_hit = trie.suspicious_match(user_url)

    risk = calculate_risk(user_url, bloom_hit, trie_hit)

    print(f"⚠ Risk Score: {risk}")

    if risk >= 60:
        print("❌ PHISHING DETECTED")
    else:
        print("✅ SAFE WEBSITE")
