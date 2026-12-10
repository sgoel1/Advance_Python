import pandas as pd

events = [
    {"user_id": 101, "amount": 50},
    {"user_id": 102, "amount": 30},
    {"user_id": 101, "amount": 20},
    {"user_id": 103, "amount": 100},
    {"user_id": 102, "amount": 70},
    {"user_id": 101, "amount": 10}
]


def event_metrics(events):
    user_dict = {}
    for event in events:
        user_id = event["user_id"]
        if user_id in user_dict:
            user_dict[user_id]["total_spent"] += event["amount"]
            user_dict[user_id]["purchase_count"] += 1
        else:
            user_dict[user_id] = {"total_spent": event["amount"], "purchase_count": 1}

    return user_dict


if __name__ == "__main__":
    print(event_metrics(events))



def read_csv_file(file_path, chunk_size = 100000):
    total_purchasing_amt = 0
    records = pd.read_csv(file_path, chunksize=chunk_size)
    for record in records:
        if record["event_type"] == "purchase":
            total_purchasing_amt += record["amount"]

