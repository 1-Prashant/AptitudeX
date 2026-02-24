"""Advanced operations for Medium and Hard levels."""
import random
import math


# ── MEDIUM ──────────────────────────────────────────────────────────────────

def profit_loss():
    cp = random.randint(100, 2000)
    pct = random.randint(5, 40)
    kind = random.choice(["profit", "loss"])
    if kind == "profit":
        sp = round(cp * (1 + pct / 100))
        q = f"A shopkeeper buys an article for ₹{cp} and sells it at {pct}% profit. Find the selling price."
    else:
        sp = round(cp * (1 - pct / 100))
        q = f"A shopkeeper buys an article for ₹{cp} and sells it at {pct}% loss. Find the selling price."
    return q, sp


def simple_interest():
    p = random.randint(500, 10000) // 100 * 100
    r = random.randint(2, 15)
    t = random.randint(1, 5)
    si = round(p * r * t / 100)
    q = f"Find the Simple Interest on ₹{p} at {r}% per annum for {t} year(s)."
    return q, si


def ratio_proportion():
    a, b = random.randint(2, 10), random.randint(2, 10)
    total = random.randint(50, 500) // (a + b) * (a + b)
    share = random.choice(["first", "second"])
    if share == "first":
        ans = total * a // (a + b)
    else:
        ans = total * b // (a + b)
    q = (f"₹{total} is divided between two persons in the ratio {a}:{b}. "
         f"Find the {share} person's share.")
    return q, ans


def time_work():
    a_days = random.randint(6, 20)
    b_days = random.randint(6, 20)
    together = round((a_days * b_days) / (a_days + b_days), 2)
    q = (f"A can complete a work in {a_days} days and B can complete it in {b_days} days. "
         f"In how many days will they finish the work together? (Round to 2 decimal places)")
    return q, together


def speed_distance_time():
    speed = random.randint(40, 120)
    time_hr = random.randint(1, 5)
    scenario = random.choice(["distance", "time", "speed"])
    if scenario == "distance":
        dist = speed * time_hr
        q = f"A car travels at {speed} km/h for {time_hr} hour(s). What is the total distance covered?"
        return q, dist
    elif scenario == "time":
        dist = speed * time_hr
        q = f"A car covers {dist} km at a speed of {speed} km/h. How many hours does it take?"
        return q, time_hr
    else:
        dist = speed * time_hr
        q = f"A car covers {dist} km in {time_hr} hour(s). What is its speed in km/h?"
        return q, speed


def modulus_factor():
    n = random.randint(20, 200)
    d = random.randint(3, 15)
    rem = n % d
    q = f"What is the remainder when {n} is divided by {d}?"
    return q, rem


# ── HARD ─────────────────────────────────────────────────────────────────────

def compound_interest():
    p = random.randint(1000, 10000) // 1000 * 1000
    r = random.choice([5, 8, 10, 12, 15, 20])
    t = random.randint(2, 4)
    ci = round(p * ((1 + r / 100) ** t) - p, 2)
    q = (f"Find the Compound Interest on ₹{p} at {r}% per annum "
         f"for {t} years, compounded annually. (Round to 2 decimal places)")
    return q, ci


def train_problem():
    speed = random.randint(40, 120)
    variant = random.choice(["pole", "platform", "tunnel"])
    if variant == "pole":
        time_sec = random.randint(5, 20)
        length = round(speed * 1000 / 3600 * time_sec)
        q = (f"A train running at {speed} km/h crosses a pole in {time_sec} seconds. "
             f"Find the length of the train in metres.")
        return q, length
    elif variant == "platform":
        plat_len = random.randint(100, 500)
        time_sec = random.randint(20, 60)
        train_len = round(speed * 1000 / 3600 * time_sec - plat_len)
        if train_len <= 0:
            train_len = 100
            time_sec = round((train_len + plat_len) / (speed * 1000 / 3600))
        q = (f"A train at {speed} km/h crosses a {plat_len}m platform in {time_sec} seconds. "
             f"Find the length of the train in metres.")
        return q, train_len
    else:
        tunnel_len = random.randint(200, 800)
        train_len = random.randint(100, 400)
        time_sec = round((tunnel_len + train_len) / (speed * 1000 / 3600))
        q = (f"A train of length {train_len}m travels at {speed} km/h. "
             f"How many seconds to pass through a tunnel of {tunnel_len}m?")
        return q, time_sec


def pipes_cisterns():
    a_hrs = random.randint(4, 20)
    b_hrs = random.randint(4, 20)
    variant = random.choice(["fill_together", "fill_drain"])
    if variant == "fill_together":
        together = round((a_hrs * b_hrs) / (a_hrs + b_hrs), 2)
        q = (f"Pipe A fills a tank in {a_hrs} hours and Pipe B fills it in {b_hrs} hours. "
             f"How long (in hours) to fill the tank if both are opened together? "
             f"(Round to 2 decimal places)")
        return q, together
    else:
        drain_hrs = random.randint(a_hrs + 2, a_hrs * 3)
        net = round(1 / (1 / a_hrs - 1 / drain_hrs), 2)
        q = (f"Pipe A fills a tank in {a_hrs} hours. A drain pipe empties it in {drain_hrs} hours. "
             f"How long (in hours) to fill the tank if both are open? "
             f"(Round to 2 decimal places)")
        return q, net


def mixtures_alligation():
    price1 = random.randint(20, 80)
    price2 = random.randint(price1 + 10, 120)
    mean = random.randint(price1 + 1, price2 - 1)
    ratio1 = price2 - mean
    ratio2 = mean - price1
    q = (f"In what ratio must a grocer mix two varieties of tea costing ₹{price1}/kg and "
         f"₹{price2}/kg so that the mixture costs ₹{mean}/kg? (Answer as ratio like 3:2)")
    return q, f"{ratio1}:{ratio2}"


def probability_basic():
    scenario = random.choice(["dice", "cards", "balls"])
    if scenario == "dice":
        target = random.randint(1, 6)
        q = f"A fair die is thrown once. What is the probability of getting {target}? (Answer as fraction like 1/6)"
        return q, "1/6"
    elif scenario == "cards":
        suit = random.choice(["hearts", "spades", "diamonds", "clubs"])
        q = f"A card is drawn from a well-shuffled deck of 52 cards. What is the probability it is a {suit}? (Answer as fraction)"
        return q, "1/4"
    else:
        red = random.randint(3, 8)
        blue = random.randint(3, 8)
        total = red + blue
        from math import gcd
        g = gcd(red, total)
        q = f"A bag has {red} red and {blue} blue balls. One ball is drawn randomly. What is the probability it is red? (Answer as fraction)"
        return q, f"{red // g}/{total // g}"


def permutation_combination():
    n = random.randint(4, 8)
    r = random.randint(2, min(n, 4))
    kind = random.choice(["P", "C"])
    if kind == "P":
        ans = math.perm(n, r)
        q = f"In how many ways can {r} persons be selected and arranged from a group of {n} persons? (P({n},{r}))"
    else:
        ans = math.comb(n, r)
        q = f"In how many ways can {r} persons be chosen from a group of {n} persons? (C({n},{r}))"
    return q, ans