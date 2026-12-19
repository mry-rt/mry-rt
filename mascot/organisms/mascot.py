from mascot.molecules.blush import blushes
from mascot.molecules.body import jelly_body
from mascot.molecules.ear import ears
from mascot.molecules.eye import eyes
from mascot.molecules.gloss import gloss
from mascot.molecules.mouth import mouth
from mascot.molecules.paw import paws
from mascot.atoms.animation import animate_transform
from mascot.atoms.shapes import group
from mascot.config import BOUNCE_DURATION
from mascot.molecules.tail import tails


BOUNCE_ANCHOR = (335, 312)


def bounce(content: str) -> str:
    """Make content squash and stretch like jelly, anchored at its base."""
    ax, ay = BOUNCE_ANCHOR
    squash = animate_transform(
        kind="scale",
        values="1 1;1.05 0.94;0.97 1.04;1 1",
        duration=BOUNCE_DURATION,
        key_times="0;0.3;0.6;1",
    )
    anchored = group(content, transform=f"translate({-ax} {-ay})")
    return group(group(squash + anchored), transform=f"translate({ax} {ay})")


def mascot() -> str:
    """Return the complete animated mascot, layered from back to front."""
    layers = [
        tails(),
        ears(),
        jelly_body(),
        gloss(),
        paws(),
        eyes(),
        blushes(),
        mouth(),
    ]
    return bounce("".join(layers))
