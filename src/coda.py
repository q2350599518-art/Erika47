"""Continuous engine, common clock and existing city for three portions of the cut."""
from forge import *
from lab import reveal
def scene(d,t):
    # The beat envelope always comes from the programme's uninterrupted music.
    reveal.world(d,t)
def finale(d,t):
    scene(d,t)
    if t>18.12:d.overlay(SOOT,sm(18.12,18.803,t))

