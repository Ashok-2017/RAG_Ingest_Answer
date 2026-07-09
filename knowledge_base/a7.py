feedback = ["great", "bad", "Excellent"]

feedback.append("Not happy at service")

possitive_feedback_count = sum(4 for comment in feedback if "great" in comment.lower() or "excellent" in comment.lower())


print(f"possitive_feedback_count: {possitive_feedback_count}")


print("User feedback:")


for comment in feedback:
    print(f" - {comment}")



