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
AVG_O, AVG_T, HCA, SD = 107.11, 68.32, 3.2, 11.0  # Division I averages from the Dec. 7 file (363 of 365 teams); they move by hundredths a week
ME = "Arizona"
R={ # team: (AdjOE, AdjDE, adjt) from the Torvik file, retrieved Dec. 14, 2026 (stored copy 14:09 UTC)
"Arizona":(123.95,94.94,71.58),
"Arkansas":(119.42,100.53,67.38),
"Northern Illinois":(112.05,114.96,63.72),
"Incarnate Word":(95.90,110.69,68.82),
"Iowa State":(115.26,90.67,67.44),
"UCF":(117.67,104.60,70.01),
"Kansas State":(108.71,102.35,70.94),
"BYU":(121.51,98.59,71.60),
"Arizona State":(114.02,100.74,65.93),
"Texas Tech":(116.79,92.32,66.43),
"Utah":(106.40,105.86,66.30),
"West Virginia":(120.82,96.04,64.79),
"Cincinnati":(118.64,98.11,67.57),
"Houston":(123.05,91.25,66.06),
"TCU":(116.90,98.46,68.47),
"Oklahoma State":(120.70,99.26,70.61),
"Kansas":(122.24,92.51,72.68),
"Baylor":(117.13,98.13,69.16),
"Colorado":(109.45,100.61,68.74)}
GAMES = [("Arkansas", "N"), ("Northern Illinois", "H"), ("Incarnate Word", "H"), ("Iowa State", "A"), ("UCF", "H"), ("Kansas State", "A"), ("BYU", "H"), ("Arizona State", "H"), ("Texas Tech", "A"), ("Utah", "H"), ("West Virginia", "A"), ("Cincinnati", "A"), ("Houston", "H"), ("TCU", "H"), ("Arizona State", "A"), ("Oklahoma State", "A"), ("Kansas", "H"), ("BYU", "A"), ("Baylor", "H"), ("Colorado", "H"), ("Houston", "A")]  # (opponent, "H"/"A"/"N") for every game not yet played, in order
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
