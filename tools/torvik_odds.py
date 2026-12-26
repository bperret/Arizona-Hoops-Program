"""Win chances from Bart Torvik's free ratings file, for Arizona's remaining games.

Torvik's own game predictions need a browser. His full ratings table is a plain
CSV that WebFetch can read: https://barttorvik.com/2027_team_results.csv
Columns used: adjoe (5th), adjde (7th), adjt (last). Put each opponent's three
numbers in R, and the Division I averages of adjoe and adjt in AVG_O and AVG_T.

Method: possessions = tempo_a * tempo_b / AVG_T; points = AdjO * opp AdjD
/ AVG_O * possessions / 100; home team +1.6, away team -1.6; win chance =
normal CDF(margin / 11). Checked against Torvik's own Dec. 3 game numbers:
most land within a few points.

Usage: python3 tools/torvik_odds.py  -> prints one line per remaining game.
"""
import math
AVG_O, AVG_T, HCA, SD = 107.70, 68.44, 3.2, 11.0  # Division I averages from the Dec. 26 file (363 of 365 teams). Refresh them each week: offense rose 0.59 from Dec. 7
ME = "Arizona"
R={ # team: (AdjOE, AdjDE, adjt) from the Torvik file, retrieved Dec. 26, 2026 (games through Dec. 23)
"Arizona":(124.41,95.11,72.08),
"Incarnate Word":(95.35,109.87,68.11),
"Iowa State":(114.47,90.87,67.95),
"UCF":(117.94,104.74,68.99),
"Kansas State":(110.34,103.52,70.62),
"BYU":(120.92,97.72,71.07),
"Arizona State":(114.55,101.04,65.89),
"Texas Tech":(117.27,94.01,65.10),
"Utah":(106.42,106.55,66.32),
"West Virginia":(122.43,98.00,64.65),
"Cincinnati":(116.84,97.54,69.05),
"Houston":(123.52,91.87,66.11),
"TCU":(118.30,100.37,69.01),
"Oklahoma State":(120.64,99.89,71.39),
"Kansas":(123.50,93.87,72.37),
"Baylor":(117.55,98.57,69.46),
"Colorado":(113.41,103.16,67.82)}
GAMES = [("Incarnate Word", "H"), ("Iowa State", "A"), ("UCF", "H"), ("Kansas State", "A"), ("BYU", "H"), ("Arizona State", "H"), ("Texas Tech", "A"), ("Utah", "H"), ("West Virginia", "A"), ("Cincinnati", "A"), ("Houston", "H"), ("TCU", "H"), ("Arizona State", "A"), ("Oklahoma State", "A"), ("Kansas", "H"), ("BYU", "A"), ("Baylor", "H"), ("Colorado", "H"), ("Houston", "A")]  # (opponent, "H"/"A"/"N") for every game not yet played, in order
def phi(x): return 0.5 * (1 + math.erf(x / math.sqrt(2)))
def game(opp, loc):
    a, b = R[ME], R[opp]
    poss = a[2] * b[2] / AVG_T
    pa = a[0] * b[1] / AVG_O * poss / 100
    pb = b[0] * a[1] / AVG_O * poss / 100
    e = {"H": HCA / 2, "A": -HCA / 2, "N": 0}[loc]
    pa, pb = pa + e, pb - e
    return round(100 * phi((pa - pb) / SD)), round(pa), round(pb)
if __name__ == "__main__":
    tot = 0
    for opp, loc in GAMES:
        wp, x, y = game(opp, loc); tot += wp / 100
        print(f"{opp:18} {loc}  {wp}%  {x}-{y}")
    print(f"Expected wins in remaining games: {tot:.2f}")
