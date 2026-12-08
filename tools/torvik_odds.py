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
AVG_O, AVG_T, HCA, SD = 107.11, 68.32, 3.2, 11.0  # Dec. 7, 2026: averages over 363 of 365 teams
ME = "Arizona"
R={ # team: (AdjOE, AdjDE, adjt) from the Torvik file, retrieved Dec. 7, 2026 (stored copy 23:16 UTC)
"Houston":(124.17,90.34,66.57),"High Point":(113.62,99.10,69.54),"Louisiana":(98.13,108.26,65.02),"Washington State":(110.14,109.27,65.62),
"South Carolina":(111.59,99.27,66.73),"Alabama":(119.53,101.32,74.21),"Tennessee":(116.77,94.96,67.20),"Kentucky":(118.50,103.62,66.54),
"Texas A&M":(117.10,96.75,77.16),"Texas":(119.77,95.83,71.41),"Auburn":(118.90,98.56,67.04),"Arkansas":(118.75,100.55,67.14),
"Georgia":(116.87,101.88,69.92),"Vanderbilt":(120.97,93.62,68.81),"Ole Miss":(114.82,92.81,69.57),"Oklahoma":(111.36,102.43,66.38),
"Florida":(124.56,97.21,65.70),"Mississippi State":(115.47,101.26,67.34),"Missouri":(117.73,100.63,68.07),"LSU":(119.01,98.69,70.45),
"Arizona":(122.11,93.98,71.46),"Tennessee Tech":(113.24,108.58,75.65),"Northern Illinois":(113.81,116.05,63.26),"Incarnate Word":(95.65,112.22,68.81),
"Iowa State":(115.04,91.52,67.30),"UCF":(116.76,104.83,70.17),"Kansas State":(109.27,103.75,70.70),"BYU":(122.50,100.02,71.19),
"Arizona State":(114.45,101.64,65.22),"Texas Tech":(118.50,93.71,65.98),"Utah":(106.10,103.12,65.75),"West Virginia":(117.65,96.72,65.79),
"Cincinnati":(118.82,98.28,67.10),"TCU":(118.08,100.32,68.41),"Oklahoma State":(121.55,99.40,69.88),"Kansas":(122.13,91.95,72.43),
"Baylor":(117.59,98.67,68.75),"Colorado":(109.89,100.06,69.10)}
GAMES = [("Tennessee Tech", "H"), ("Arkansas", "N"), ("Northern Illinois", "H"), ("Incarnate Word", "H"), ("Iowa State", "A"), ("UCF", "H"), ("Kansas State", "A"), ("BYU", "H"), ("Arizona State", "H"), ("Texas Tech", "A"), ("Utah", "H"), ("West Virginia", "A"), ("Cincinnati", "A"), ("Houston", "H"), ("TCU", "H"), ("Arizona State", "A"), ("Oklahoma State", "A"), ("Kansas", "H"), ("BYU", "A"), ("Baylor", "H"), ("Colorado", "H"), ("Houston", "A")]  # (opponent, "H"/"A"/"N") for every game not yet played, in order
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
