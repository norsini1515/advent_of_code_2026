# -*- coding: utf-8 -*-
"""
Created on Fri Dec 4 09:43:54 2026

@author: orsin005

Advent of code day 4
--- Day 4: Perilous Pier ---
The ever-growing train slowly rolls to a stop near an array of shipping containers at the top secret North Pole port. 
Although these containers surely hold many useful things, the Elves are specifically looking for a shipment of parabolas.
The shipping containers are normally well-organized, but things have fallen into mild disarray due to the recent weather. 
Even the barcodes on the shipping containers have been too damaged to read clearly!
You'll need to repair the shipping container barcodes before you can track down the parabolas. 
You go to make a list of all of the existing barcodes, but one of the Elves seems to have anticipated this situation 
and has already put together the list (your puzzle input) for you.

Each line of text in the list represents a single barcode. 
Barcodes consist of an ordered list of any of six colors: red (r), orange (o), yellow (y), green (g), blue (b), and violet (v).
However, none of the barcodes are in good condition, and parts of the barcodes can't be read at all; 
whenever a color can't be determined, a question mark (?) is given instead.

Because of the damage, all of the barcodes need to be reprinted. There is a barcode printer available, but it costs money to use due to a licensing agreement nobody can quite remember.
Strangely, the barcode printer charges money per instruction and not based on the length of the barcode being printed. 
Each instruction consists of a single color, and once you push "print", it will repeat that list of instructions until it 
has produced a barcode of the desired length. (Once a barcode is printed, the printer's memory is cleared automatically, 
so you can't reuse instructions between barcodes.)

So, to produce the barcode rgbrgbrgbr, you could provide the printer with the instructions rgbrgbrgbr, but that would be more expensive than necessary. 
Instead, you'll need to give it the shortest sequence of instructions possible. 
If you provide the printer with merely rgb, then it will repeat that sequence until the correct length is reached, 
producing exactly the desired output of rgbrgbrgbr (the final gb or any future rgbs are cut off automatically). 
So, the fewest instructions you could give the barcode printer to produce rgbrgbrgbr is 3.
The next barcode, ?rv, contains an illegible color. These colors probably weren't important anyway, 
so you can have the barcode printer produce any color you like in those positions. 
So, while instructions like orv would cause the barcode to produce output matching the two known colors in the correct positions, 
you can be more efficient; the instructions vr would cost only 2 and produce the barcode vrv (cutting off the next rvrvrvr...), 
matching all of the known colors in the barcode you're trying to replace.

The barcode o??v???y requires a minimum of five instructions to reproduce, such as ovyvo. 
These instructions would cause the barcode printer to produce ovyvoovy.

The barcode ??bg?v?? requires a minimum of four instructions; one way to do this is with bvbg, producing bvbgbvbg.
The barcode ??b????? requires a minimum of one instruction, b, which produces bbbbbbbb.

The fully-illegible barcode ??? can be replaced by sending the printer any instructions, 
so the minimum number of required instructions is one (like, for example, r, which would produce rrr).
So, in this example, the total number of instructions required to produce every barcode is 16 (3 + 2 + 5 + 4 + 1 + 1).

Figure out the fewest number of instructions required to reprint each barcode in the list.
"""
import re
import sys
from dsdpy.core import log
from pathlib import Path
import numpy as np
from directories import inputdir
import pandas as pd

logger = log.getLogger('day4')
DEBUG_MAX_ROWS:int = 10
WILDCARD:str = '?'

BARCODE_FILE:str = 'input0.txt'

def read_barcodes(input_file: Path, merge_codes: bool = False) -> str | list[str]:
    """
    Read the barcodes from the input file.

    Parameters
    ----------
    input_file : Path
        File with one barcode per line. Blank lines are skipped.
    merge_codes : bool, optional
        If True, join every line into one long barcode (Part 2).
        If False, return one barcode per line (Part 1). The default is False.

    Returns
    -------
    str | list[str]
        The single merged barcode if merge_codes is True, otherwise a list
        of barcodes.
    """
    logger.debug(f"Reading barcodes from {input_file} ({merge_codes=})")
    barcodes: list[str] = [line.strip() for line in input_file.read_text().splitlines() if line.strip()]
    if merge_codes:
        return ''.join(barcodes)
    return barcodes

def assemble_barcodes(barcodes: list[str]) -> pd.DataFrame:
    """
    Build a DataFrame with one row per barcode and some descriptive columns.

    Parameters
    ----------
    barcodes : list[str]
        Barcodes as read from the input file.

    Returns
    -------
    pd.DataFrame
        Columns:
            barcode : the barcode string
            length : number of positions in the barcode
            n_wildcards : number of WILDCARD positions
            n_known : number of known (non-WILDCARD) positions
            unique_colors : sorted string of the distinct known colors
    """
    df: pd.DataFrame = pd.DataFrame({'barcode': barcodes})
    df['length'] = df['barcode'].str.len()
    df['n_wildcards'] = df['barcode'].str.count(re.escape(WILDCARD))
    df['n_known'] = df['length'] - df['n_wildcards']
    df['unique_colors'] = df['barcode'].map(lambda code: ''.join(sorted(set(code) - {WILDCARD})))
    return df

def determine_min_instructions(barcode: str) -> str:
    """
    Find the shortest instruction sequence that reproduces a barcode.

    Tries instruction lengths from 1 upward. For each length n, the barcode is
    padded with WILDCARD to a multiple of n and wrapped into a table of width n,
    so each column is one instruction repeated. Length n works when every
    column has at most one known (non-WILDCARD) color.

    Parameters
    ----------
    barcode : str
        Barcode of colors, with WILDCARD marking unknown positions.

    Returns
    -------
    str
        The instructions. A column with no known color holds WILDCARD,
        meaning any color works there. len() of the result is the
        minimum number of instructions.
    """
    instructions: list[str] = []
    logger.debug(f"Determining minimum instruction for {barcode=}")

    barcode_length: int = len(barcode)
    logger.debug(f"{barcode_length=}")

    for i in range(barcode_length):
        working_barcode: str = barcode
        # pad the working barcode with WILDCARD up to a multiple of the instruction length
        pad_amount: int = -barcode_length % (i + 1)
        logger.debug(f"{i+1=}, {pad_amount=}")
        if pad_amount != 0:
            working_barcode += WILDCARD * pad_amount
            logger.debug(f"Padded working barcode to length {len(working_barcode)}: {working_barcode}", depth=2)

        # wrap into rows of width i+1, so each column is one instruction repeated
        barcode_table: np.ndarray = np.array([list(working_barcode[j:j+i+1]) for j in range(0, len(working_barcode), i+1)])
        logger.debug(f"Barcode table for instruction length {i + 1}:\n{barcode_table}", depth=2)

        # known colors in each column, with the wildcards removed
        column_colors: list[np.ndarray] = [np.unique(col[col != WILDCARD]) for col in barcode_table.T]
        if all(len(colors) <= 1 for colors in column_colors):
            # each instruction is the column's known color, or WILDCARD if any color works
            instructions = [colors[0] if colors.size else WILDCARD for colors in column_colors]
            break
        else:
            logger.debug(f"Instruction of length {i + 1} does not work for barcode {working_barcode}")

    return ''.join(instructions)



if __name__ == '__main__':
    log.configure('day4', level=log.INFO)
    logger.section("Starting Day 4")

    barcode_path: Path = inputdir / 'day4' / BARCODE_FILE
    barcodes: list[str] = read_barcodes(barcode_path)
    if not barcodes:
        logger.error("No barcodes found")
        sys.exit(1)

    barcode_df: pd.DataFrame = assemble_barcodes(barcodes)
    logger.debug(f"Barcode DataFrame head:\n{barcode_df.head()}")

    if len(barcodes) > DEBUG_MAX_ROWS:
        logger.warning("Barcodes array is large, debug mode disabled")
        logger.setLevel(log.INFO)

    # Part 1: each line is its own barcode
    barcode_df['instruction'] = barcode_df['barcode'].apply(determine_min_instructions)
    barcode_df['len_instruction'] = barcode_df['instruction'].str.len()
    logger.info(f"Total instructions: {barcode_df['len_instruction'].sum()}")

    # Part 2: the whole document is one barcode
    merged_barcode: str = read_barcodes(barcode_path, merge_codes=True)
    logger.info(f"Merged barcode length: {len(merged_barcode)}")
    merged_instruction: str = determine_min_instructions(merged_barcode)
    logger.info(f"Merged barcode instructions: {len(merged_instruction)}")