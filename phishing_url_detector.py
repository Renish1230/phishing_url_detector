import re

def score_url(url):
    score = 0

    if len(url) > 75:
        score+=2

    if "@" in url:
        score+=3

    suspicious_words = ["login","verify","secure","password","account"]

    for word in suspicious_words:
        if word in url.lower():
            score+=1

    if re.search(r"https?://\d+\.\d+\.\d+\.\d+", url):
        score+=3
    return score

while True:
    print("--------PHISHING--URL--Detector")
    url = input("Enter URL: ")
    risk = score_url(url)

    print(f"Risk Score: {risk}")

    if risk >= 5:
        print("High risk!!")
    elif risk >= 2:
        print("Medium risk!!")
    else:
        print("Low risk!!")

    choice = input("Do you want to try again? (y/n): ")

    if choice.lower() != "y":
        print("GoodBye!!")
        break