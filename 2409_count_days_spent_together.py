class Solution:
    def countDaysTogether(
        self, arriveAlice: str, leaveAlice: str, arriveBob: str, leaveBob: str
    ) -> int:
        days_in_month_map = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
        days_through_year_at_month = []
        running_total = 0
        for num in days_in_month_map:
            days_through_year_at_month.append(running_total)
            running_total += num

        print(days_through_year_at_month)

        def parse_date_strings(date_string: str) -> int:
            split = date_string.split("-")
            month = int(split[0])
            day = int(split[1])
            return days_through_year_at_month[month - 1] + day

        arriveAlice = parse_date_strings(arriveAlice)
        leaveAlice = parse_date_strings(leaveAlice)
        arriveBob = parse_date_strings(arriveBob)
        leaveBob = parse_date_strings(leaveBob)

        print(arriveAlice, leaveAlice, arriveBob, leaveBob)

        # if alice and bob arrive the same day
        if arriveAlice == arriveBob:
            return min(leaveAlice - arriveAlice + 1, leaveBob - arriveBob + 1)

        # bob arrives first
        if arriveBob < arriveAlice:
            # he leaves before alice arrives, no overlap
            if leaveBob < arriveAlice:
                return 0
            # he leaves before alice leaves
            if leaveBob <= leaveAlice:
                return leaveBob - arriveAlice + 1
            # if he leaves after alice leaves, they are together for the duration of alice
            return leaveAlice - arriveAlice + 1

        # alice arrives first
        if arriveAlice < arriveBob:
            # she leaves before bob arrives
            if leaveAlice < arriveBob:
                return 0
            # she leaves before bob leaves
            if leaveAlice <= leaveBob:
                return leaveAlice - arriveBob + 1
            # if she leaves after bob leaves, they are together for the duration of bob
            return leaveBob - arriveBob + 1


if __name__ == "__main__":
    solution = Solution()
    assert solution.countDaysTogether("08-15", "08-18", "08-16", "08-19") == 3
    assert solution.countDaysTogether("10-01", "10-31", "11-01", "12-31") == 0
    assert solution.countDaysTogether("10-20", "12-22", "06-21", "07-05") == 0
    assert solution.countDaysTogether("09-01", "10-19", "06-19", "10-20") == 49
    assert solution.countDaysTogether("03-05", "07-14", "04-14", "09-21") == 92
    assert solution.countDaysTogether("01-01", "12-31", "01-01", "12-31") == 365
