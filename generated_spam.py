import random
import csv

# Define types of spam messages
scam_types = [
    "Lottery Win", "Bank Fraud Alert", "Fake Job Offer", "Phishing Scam",
    "Gift Card Scam", "Fake Subscription", "Crypto Scam", "Fake Tax Refund",
    "Unpaid Invoice", "Romance Scam"
]

# Sample spam message templates
spam_templates = [
    "Congratulations! You have won $1,000,000 in the {scam} lottery. Claim now!",
    "🚨 Your bank account is compromised. Urgent verification needed! Click here.",
    "You have an unpaid invoice of ${amount}. Pay now to avoid legal action!",
    "Final notice: Your {service} subscription will be canceled. Renew now!",
    "Your tax refund of ${amount} is pending. Claim before it expires!",
    "You've received a $500 Amazon gift card! Click here to claim.",
    "Get rich now! Invest in crypto and earn {percentage}% profits instantly.",
    "Your credit card will be deactivated soon. Confirm details now.",
    "🚀 Exclusive job opportunity! Earn $5,000 per week from home. Apply now!",
    "You've received a romantic message from a secret admirer! Click here to read."
]

# Function to generate random spam messages
def generate_spam_messages(n):
    spam_data = []
    for _ in range(n):
        scam_type = random.choice(scam_types)
        template = random.choice(spam_templates)
        message = template.format(
            scam=scam_type,
            amount=random.randint(100, 5000),
            percentage=random.randint(100, 1000),
            service=random.choice(["Netflix", "Spotify", "Hulu", "Amazon Prime"])
        )
        spam_data.append(["spam", message])
    return spam_data

# Generate 3,000 spam messages
spam_messages = generate_spam_messages(3000)

# Save to CSV file
with open("generated_spam.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Label", "Message"])  # Column headers
    writer.writerows(spam_messages)

print("✅ 3,000 spam messages successfully generated and saved to 'generated_spam.csv'!")
