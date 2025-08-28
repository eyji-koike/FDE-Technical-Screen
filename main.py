from enum import Enum
from operator import xor


BULKY_VOLUME_THRESHOLD_CUBIC_CM = 1000000
HEAVY_THRESHOLD_KG = 20
MAX_DIMENSION_THRESHOLD_CM = 150

class stacks(str, Enum):
    STANDARD = 'STANDARD'
    SPECIAL = 'SPECIAL'
    REJECTED = 'REJECTED'


def is_bulky(w: int, h: int, l: int):
    """ 
    This function calculates is a package is bulky
    Args:
        w: the width in centimeters of the object
        h: the height in centimeters of the object
        l: the length in centimeters of the object

    Returns:
        True: if any dimension is bigger than MAX_DIMENSION_THRESHOLD_CM
        True: if the volume is bigger than BULKY_VOLUME_THRESHOLD
        False: none of the above
    """
    if any(d > MAX_DIMENSION_THRESHOLD_CM for d in [w,h,l]):
        return True
    elif (w * h * l) > BULKY_VOLUME_THRESHOLD_CUBIC_CM:
        return True
    else:
        return False

def is_heavy(m: int):
    """
    this function calculates if the object is heavy
    Args:
        m: the mass in kg
    Returns:
        True: if the mass is bigger than HEAVY_THRESHOLD_KG
        False: if lower than HEAVY_THRESHOLD_KG
    """
    return m > HEAVY_THRESHOLD_KG

def sort(width: int, height: int, length: int, mass: int):
    """ 
    This function returns the stack for a package 
    Args:
        m: the mass in kg
        w: the width in centimeters of the object
        h: the height in centimeters of the object
        l: the length in centimeters of the object
    Returns:
        STANDARD: if not heavy and not bulky
        SPECIAL: if either heavy or bulky
        REJECTED: if bulky and heavy
    Raises:
        NotImplementedError: if we fall into something weird and very unlikely
    """
    message = "{type}"
    heavy = is_heavy(m=mass)
    bulky = is_bulky(w=width, h=height, l=length)
    if not heavy and not bulky:
        return message.format(type=stacks.STANDARD)
    if xor(bulky, heavy):
        return message.format(type=stacks.SPECIAL)
    if heavy and bulky:
        return message.format(type=stacks.REJECTED)
    raise NotImplementedError
    