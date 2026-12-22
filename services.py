def normalize_users(raw_users):
    users = []
    for user in raw_users:
        address = user.get("address") or {}   # {} if missing, so no crash
        company = user.get("company") or {}
        users.append({
            "name": user.get("name") or "N/A",
            "email": user.get("email") or "N/A",
            "city": address.get("city") or "N/A",
            "company": company.get("name") or "N/A",
        })
    return users


def filter_users(users, keyword):
    keyword = keyword.strip().lower()   # ignore spaces and capitals
    if not keyword:
        return []
    return [
        user for user in users
        if keyword in user["name"].lower() or keyword in user["city"].lower()
    ]