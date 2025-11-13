sensational = ["shocking", "unbelievable", "breaking", "virus", "secret"]
spam_domains = ["abc.xyz", "clickme.com", "newstoday.vip"]

def detect_fake(headline, url):
    score = 0
    if any(w in headline.lower() for w in sensational):
        score += 1
    if any(d in url.lower() for d in spam_domains):
        score += 1
    if "!" in headline:
        score += 1

    return ["Real", "Suspicious", "Likely Fake"][min(score, 2)]

h = input("Headline: ")
u = input("URL: ")
print("Prediction:", detect_fake(h, u))
