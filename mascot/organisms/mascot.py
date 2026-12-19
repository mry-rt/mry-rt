from mascot.molecules.blush import blushes
from mascot.molecules.body import jelly_body
from mascot.molecules.ear import ears
from mascot.molecules.eye import eyes
from mascot.molecules.gloss import gloss
from mascot.molecules.mouth import mouth
from mascot.molecules.paw import paws
from mascot.molecules.tail import tails


def mascot() -> str:
    """Return the complete mascot, layered from back to front."""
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
    return "".join(layers)
