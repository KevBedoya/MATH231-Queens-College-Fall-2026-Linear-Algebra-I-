"""
play.py -- watch your code work, live.

PROVIDED.  Run it once your functions work:

    python play.py           the pictures for the choice TRACK names
    python play.py plane     the least-squares plane, in 3-D      (Choice 1)
    python play.py build     a cat rebuilt one eigencat at a time (Choice 2)
    python play.py walk      walks along the first four eigencats (Choice 2)

Each one opens in its own window.  Close the window to move on to the next.
Nothing here is graded -- it is for you.
"""

import sys

import matplotlib.pyplot as plt
import numpy as np

import data
import viz
import project2 as p2


def show_plane():
    names = ["living_area", "quality"]
    X, y, _, _ = data.houses(names)
    coef = p2.fit(X, y)
    viz.show_plane(X, y, coef, ["living area (sq ft)", "quality (1-10)"],
                   title=f"price = {coef[0]:,.0f} + {coef[1]:,.1f} x area "
                         f"+ {coef[2]:,.0f} x quality")
    plt.show()


def _eigencats(k):
    train, test = data.cats()
    Xc, mu = p2.center(p2.to_vectors(train))
    E, lam = p2.eigencats(Xc, k)
    return test, mu, E, lam


def show_build():
    test, mu, E, lam = _eigencats(400)
    x = p2.to_vectors(test)[0]
    viz.watch_build(x, mu, E, p2.project(x, mu, E),
                    title="Test cat 0, one eigencat at a time")
    plt.show()


def show_walk():
    test, mu, E, lam = _eigencats(4)
    viz.watch_walk(mu, E, lam)
    plt.show()


if __name__ == "__main__":
    shows = {"plane": show_plane, "build": show_build, "walk": show_walk}
    by_track = {"houses": ["plane"], "eigencats": ["build", "walk"]}
    track = str(getattr(p2, "TRACK", "")).strip().lower()
    chosen = sys.argv[1:] or by_track.get(track, list(shows))
    for name in chosen:
        if name not in shows:
            sys.exit(f"Unknown picture {name!r}: use plane, build or walk.")
        try:
            shows[name]()
        except NotImplementedError:
            print(f"{name}: a function it needs is not written yet.")
