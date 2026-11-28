#!/usr/bin/env python3
"""Exact F2 comparator-chain kernels, stored as two-state subtraction tensors."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Kernel:
    """H_a(u,w)=[u<=w][(w-u)&a=0] on two retained width-bit words.

    The label is acquired by this typed constructor or a proved chain join.
    This is not a recognizer for arbitrary affine lists or carry networks.
    """
    width: int
    mask: int

    def __post_init__(self):
        if type(self.width) is not int or self.width < 0:
            raise ValueError("nonnegative integer width required")
        if type(self.mask) is not int or not 0 <= self.mask < 1 << self.width:
            raise ValueError("mask must fit the word width")

    def join(self, other):
        """Sum the shared middle word in F2; require it has no outside incidence."""
        if self.width != other.width:
            raise ValueError("different word widths")
        mask = (self.mask + other.mask + 1) & ((1 << self.width)-1)
        return Kernel(self.width, mask)

    def tables(self):
        """LSB-first 16-entry tables indexed by (u,w,borrow_in,borrow_out)."""
        result = []
        for flag in bits(self.mask, self.width):
            table = 0
            for u in (0, 1):
                for w in (0, 1):
                    for before in (0, 1):
                        raw = w-u-before
                        after = int(raw < 0)
                        difference = raw+2*after
                        if not (flag and difference):
                            index = (u << 3) | (w << 2) | (before << 1) | after
                            table |= 1 << index
            result.append(table)
        return tuple(result)

    def evaluate(self, u, w):
        if not (0 <= u < 1 << self.width and 0 <= w < 1 << self.width):
            raise ValueError("word does not fit the width")
        # Byte conversion is linear in the descriptor length. Do not repeatedly
        # shift a width-bit Python integer and silently call that O(width).
        ub, wb = bits(u, self.width), bits(w, self.width)
        state = (1, 0)
        for table, x, y in zip(self.tables(), ub, wb):
            state = tuple(sum(state[before] * ((table >> ((x << 3) | (y << 2) |
                          (before << 1) | after)) & 1) for before in (0, 1)) % 2
                          for after in (0, 1))
        return state[0]


def bits(word, width):
    data = word.to_bytes((width+7)//8, "little")
    return tuple((data[i//8] >> (i%8)) & 1 for i in range(width))


def chain(width, length):
    if type(length) is not int or length < 1:
        raise ValueError("positive integer chain length required")
    return Kernel(width, (length-1) & ((1 << width)-1))
