def is_book_available(total_copies, borrowed_copies):
    if total_copies <= 0:
        return False

    if borrowed_copies < 0:
        return False

    if borrowed_copies > total_copies:
        return False

    return borrowed_copies < total_copies
