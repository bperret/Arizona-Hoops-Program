"""KenPom-based win chances for Arizona's remaining games.

KenPom's own game predictions (FanMatch) are for subscribers. This script
uses the free KenPom home-page ratings instead. Paste each team's AdjO,
AdjD and AdjT into RATINGS, and the D-I averages into AVG_O and AVG_T
(average the AdjO and AdjT columns of all 365 teams on the home page).

Method: possessions = tempo_a * tempo_b / AVG_T; points = AdjO * opp AdjD
/ AVG_O * possessions / 100; home team +1.6, away team -1.6 (3.2-point
home edge); win chance = normal CDF(margin / 11).

Usage: python3 tools/kenpom_odds.py  -> prints wp and pj for each game.
Paste wp and pj into G in index.html. Keep Torvik's numbers in tw and tpj.
"""
import math
AVG_O, AVG_T, HCA, SD = 108.1433, 68.2047, 3.2, 11.0
RATINGS = {  # team: (AdjO, AdjD, AdjT), KenPom home page, Dec. 3, 2026
    "Arizona": (125.8, 95.9, 71.4), "St. John's": (122.4, 95.6, 72.3),
    "Tennessee Tech": (113.6, 108.7, 75.8), "Arkansas": (121.8, 101.3, 67.8),
    "Northern Illinois": (112.8, 115.4, 64.5), "Incarnate Word": (99.6, 114.2, 68.5),
    "Iowa State": (116.1, 92.8, 67.9), "UCF": (117.7, 104.9, 70.3),
    "Kansas State": (109.5, 106.7, 71.1), "BYU": (125.0, 103.7, 70.0),
    "Arizona State": (115.6, 104.4, 65.5), "Texas Tech": (119.4, 95.3, 65.1),
    "Utah": (105.7, 104.0, 65.8), "West Virginia": (119.8, 97.1, 65.8),
    "Cincinnati": (118.4, 97.0, 67.4), "Houston": (127.5, 90.3, 66.3),
    "TCU": (120.5, 101.0, 68.6), "Oklahoma State": (121.5, 99.8, 70.3),
    "Kansas": (123.2, 92.5, 71.6), "Baylor": (117.3, 98.2, 68.2),
    "Colorado": (112.2, 101.4, 68.6),
}
GAMES = [  # (opponent, H/A/N) for every game not yet played, in order
    ("St. John's", "A"), ("Tennessee Tech", "H"), ("Arkansas", "N"),
    ("Northern Illinois", "H"), ("Incarnate Word", "H"), ("Iowa State", "A"),
    ("UCF", "H"), ("Kansas State", "A"), ("BYU", "H"), ("Arizona State", "H"),
    ("Texas Tech", "A"), ("Utah", "H"), ("West Virginia", "A"),
    ("Cincinnati", "A"), ("Houston", "H"), ("TCU", "H"),
    ("Arizona State", "A"), ("Oklahoma State", "A"), ("Kansas", "H"),
    ("BYU", "A"), ("Baylor", "H"), ("Colorado", "H"), ("Houston", "A"),
]

def phi(x):
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))

def game(opp, loc, me="Arizona"):
    a, b = RATINGS[me], RATINGS[opp]
    poss = a[2] * b[2] / AVG_T
    pa = a[0] * b[1] / AVG_O * poss / 100
    pb = b[0] * a[1] / AVG_O * poss / 100
    edge = {"H": HCA / 2, "A": -HCA / 2, "N": 0}[loc]
    pa, pb = pa + edge, pb - edge
    return round(100 * phi((pa - pb) / SD)), round(pa), round(pb)

if __name__ == "__main__":
    total = 0
    for opp, loc in GAMES:
        wp, a, b = game(opp, loc)
        total += wp / 100
        flag = ",even:1" if a == b else ""
        print(f"{opp:18} {loc}  wp:{wp},pj:[{a},{b}]{flag}")
    print(f"Expected wins in remaining games: {total:.2f}")
