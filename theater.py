# New Year's Eve Movie Marathon
# Write your program in this file. It's the one you turn in.
# Work in order: Level 1 first, then 2, 3, 4, 5. Run "python check.py" any time.
#
# My plan:
# Ok so I know that the theater is a martix and if I look at the chart I'll
# be able to see which has 'O' which means open and save it. 

from data import CHART, EVENTS, SHOWS


# -------- Level 1 --------
# Every open seat, as a list of (row, seat).
def open_seats(chart):
    open_seats_list = []
    for rN, r in enumerate(chart, start=1):
        for cN, c in enumerate(r, start=1):
            if c == 'O':
                open_seats_list.append((rN, cN))
    return open_seats_list


# -------- Level 2 --------
# Every way to seat `size` people side by side in one row.
# Each way is a list of (row, seat).
def all_spots(chart, size):
    all_spots_list = []
    sizeC = 0
    for rN, r in enumerate(chart, start=1):
        sizeC = 0
        for cN, c in enumerate(r, start=1):
            if c == 'O':
                sizeC += 1
            else:
                sizeC = 0
            if sizeC >= size:
               group = [(rN, s) for s in range(cN - size + 1, cN + 1)]
               all_spots_list.append(group)
                
    return all_spots_list


# -------- Level 3 --------
# The (row, seat) of the leftmost seat of the best spot, or None.
# The README has the space rule, the distance rule and the tie rules.
def best_spot(chart, size):
    return None


# -------- Level 4 --------
# Run a night of bookings and cancellations.
# Returns (final_chart, seated, waitlist).
def run_night(chart, events):
    return None


# -------- Level 5 --------
# One spot per show for a group that stays all night, with the fewest moves.
def marathon_plan(shows, size):
    return None


if __name__ == "__main__":
    # Try your functions here.
    print(open_seats(CHART))
