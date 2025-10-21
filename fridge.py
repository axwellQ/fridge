import datetime
from decimal import Decimal


def add(items, title, amount, expiration_date=None):
    if expiration_date:
        expiration_date = datetime.date.fromisoformat(expiration_date)

    new_batch = {'amount': amount, 'expiration_date': expiration_date}

    if title in items:
        items[title].append(new_batch)
    else:
        items[title] = [new_batch]


def add_by_note(items, note):
    parts = note.split()
    if len(parts) < 2:
        return

    expiration_date = None
    if len(parts) > 2:
        try:
            datetime.date.fromisoformat(parts[-1])
            expiration_date = parts[-1]
            amount = Decimal(parts[-2])
            title = ' '.join(parts[:-2])
        except ValueError:
            pass

    if expiration_date is None:
        amount = Decimal(parts[-1])
        title = ' '.join(parts[:-1])

    add(items, title, amount, expiration_date)


def find(items, needle):
    needle_lower = needle.lower()
    result = []
    for title in items:
        if needle_lower in title.lower():
            result.append(title)
    return result


def amount(items, needle):
    matching_titles = find(items, needle)
    total = Decimal('0')
    for title in matching_titles:
        for batch in items[title]:
            total += batch['amount']
    return total



