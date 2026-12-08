def get_user(users, user_id):
    for user in users:
        if user["id"] == user_id:
            return user

    return None


def calculate_average(numbers):
    return sum(numbers) / len(numbers)


def transfer_money(accounts, sender, receiver, amount):
    accounts[sender]["balance"] -= amount
    accounts[receiver]["balance"] += amount
