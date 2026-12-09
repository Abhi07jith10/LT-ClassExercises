class Solution:
    def romanToInt(self, s: str) -> int:
        total = 0
        total += s.count("I")
        total += 5 * s.count("V")
        total += 10 * s.count("X")
        total += 50 * s.count("L")
        total += 100 * s.count("C")
        total += 500 * s.count("D")
        total += 1000 * s.count("M")

        total -= 2 * s.count("IV")
        total -= 2 * s.count("IX")
        total -= 20 * s.count("XL")
        total -= 20 * s.count("XC")
        total -= 200 * s.count("CD")
        total -= 200 * s.count("CM")
        return total