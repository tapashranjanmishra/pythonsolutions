def switch_example(day):
    switch = {
        1: "Monday",
        2: "Tuesday",
        3: "Wednesday",
        4: "Thursday",
        5: "Friday",
        6: "Saturday",
        7: "Sunday"
    }
    return switch.get(day, "Invalid day")

day_num = int(input("Enter day number (1-7): "))
print(switch_example(day_num))

def switch_case(case):
    switch = {
        'case1': "This is case 1",
        'case2': "This is case 2",
        'case3': "This is case 3"
    }
    return switch.get(case, "Invalid case")

case_input = input("Enter case (case1-case3): ")
print(switch_case(case_input))
