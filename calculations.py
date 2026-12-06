"""Average mark and pass/fail calculations."""

PASS_MARK = 40


def calculate_average(marks):
    return round(sum(marks) / len(marks), 2)


def get_result(average):
    if average >= PASS_MARK:
        return "Pass"
    else:
        return "Fail"
