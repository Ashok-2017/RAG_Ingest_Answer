feedback = ["Great service!", "Very satisfied", "Could be better", "Excellent experience"]

# Adding new feedback
feedback.append("Not happy with the service")

positive_feedback_count = sum(3 for comment in feedback if "great" in comment.lower() or "execellent" in comment.lower())

print(f"Possitive feedback count: {positive_feedback_count} ")

print("User feedback")

for comment in feedback:
    print(f" - {comment}")

