# -*- coding: utf-8 -*-
"""
Created on Thur Dec 3 08:43:54 2026

@author: orsin005

Advent of code day 3
--- Day 3: Foggy Forest ---
The train comes to a stop in a large, misty forest. The Elves are here for petrichor, and they need the highest quality petrichor possible. 
The best petrichor comes from natural forests, but the Elves are having trouble remembering whether this part of the forest is natural or artificial.

The local afforestation protocols call for trees in artificial forests to be somewhat evenly spaced, 
causing them to sometimes appear in predictable arrangements. 
Even if the forest has been left unattended for a while, these predictable arrangements can sometimes still be detected.

That's where you come in. The Elves hand you a map of all of the trees in the area (your puzzle input).
The map is a grid where each position either contains a tree (#) or just ground (.). 
Your job is to count the number of times that four trees occur exactly at the four corners of a grid-aligned square.
"""
import sys
from dsdpy.core import log
from pathlib import Path
import numpy as np
from directories import inputdir


logger = log.getLogger('day3')


FOREST_FILE = "day3_forest_1.txt"
DEBUG_MAX_CELLS = 100 # forests larger than this (10x10) turn off debug logging

def read_forest(file_path: Path) -> np.ndarray:
    """Read the forest map as a boolean array, True where there is a tree."""
    logger.debug(f"Reading forest from {file_path}")
    lines: list[str] = [line.strip() for line in file_path.read_text().splitlines() if line.strip()]
    forest: np.ndarray = np.array([list(line) for line in lines])
    return forest == '#'

def count_squares(forest: np.ndarray) -> tuple[int, int]:
    """
    Count squares whose four corners are all trees.

    Each square is described by its axis-aligned bounding box of size `side`
    and an offset `t`: how far the first corner sits along the box's top edge.
    Going clockwise, the corners relative to the box's top-left are
    (0, t), (t, side), (side, side-t), (side-t, 0). t = 0 gives the
    grid-aligned squares from Part 1.

    Parameters
    ----------
    forest : np.ndarray
        Boolean grid, True where there is a tree.

    Returns
    -------
    tuple[int, int]
        (grid-aligned squares, all squares including rotated), the
        Part 1 and Part 2 answers.
    """
    rows: int
    cols: int
    rows, cols = forest.shape

    aligned_total: int = 0
    total: int = 0
    for side in range(1, min(rows, cols)):
        logger.debug(f"Checking squares of side length {side}")
        # every possible top-left corner of the bounding box has shape (rows-side, cols-side)
        box_rows: int = rows - side
        box_cols: int = cols - side

        for t in range(side):
            # corner offsets relative to the bounding box's top-left, clockwise from the top edge
            top: np.ndarray = forest[0:box_rows, t:t+box_cols]                          # (0, t)
            right: np.ndarray = forest[t:t+box_rows, side:side+box_cols]                # (t, side)
            bottom: np.ndarray = forest[side:side+box_rows, side-t:side-t+box_cols]     # (side, side-t)
            left: np.ndarray = forest[side-t:side-t+box_rows, 0:box_cols]               # (side-t, 0)

            found: int = int(np.sum(top & right & bottom & left))
            logger.debug(f"side={side}, t={t}: {found} squares")
            total += found
            
            if t == 0:
                aligned_total += found

    return aligned_total, total

if __name__ == '__main__':
    log.configure('day3', level=log.DEBUG)
    logger.section('Starting day 3 solution')

    forest_path: Path = inputdir / 'day3' / FOREST_FILE
    forest: np.ndarray = read_forest(forest_path)
    if forest.size == 0:
        logger.error("Forest is empty")
        sys.exit(1)
    elif forest.size > DEBUG_MAX_CELLS:
        logger.warning("Forest is large, debug mode disabled")
        logger.setLevel(log.INFO)

    logger.info(f"Forest info:\ntree count: {np.sum(forest)}\nsize: {forest.shape}")

    square_count: int
    rotational_square_count: int
    square_count, rotational_square_count = count_squares(forest)

    # Part 1: grid-aligned squares only
    logger.info(f"Square count: {square_count}")

    # Part 2: include rotated squares
    logger.info(f"Rotational square count: {rotational_square_count}")