def calculate_total(expenses):
    total = sum(expenses)
    return total


def find_average(expenses):

    if expenses == []:
        return 0

    average = sum(expenses) / len(expenses)
    return average