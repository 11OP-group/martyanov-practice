users = ["Admin", "Guest", "User", "Bot"]

users[users.index("User")] = "Moderator"
users[-1] = "SuperAdmin"
users.append("Newbie")

print(*users, sep = ", ")