import csv


#post functions
def users_create_through_csv(filepath):
	with open(filepath, mode='r', encoding = 'utf-8') as f:
		return list(csv.DictReader(f))

def add_created_users_in_csv(filepath, user):
    with open(filepath, mode="a", newline="", encoding="utf-8") as f:
        fieldnames = ["id", "name", "email", "status"]
        writer = csv.DictWriter(f, fieldnames=fieldnames)

        if f.tell() == 0:
            writer.writeheader()

        user = {key: user[key] for key in fieldnames}
        writer.writerow(user)


#patch function
def users_taking_from_csv(filepath):
    with open(filepath, mode='r', encoding = 'utf-8') as f:
        return list(csv.DictReader(f))