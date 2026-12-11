# Tiny LIS — 217-byte Python LIS solver

[![make.fun](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![rank](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/FandeadAlter/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817-entry/rank.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![reward](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/FandeadAlter/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817-entry/reward.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)

`main.py` is 217 bytes of Python 3.13 (standard library only). It reads the sole `/input/<id>.in`, computes each test case's longest strictly increasing subsequence length by patience sorting with `bisect` (O(N log N) per case), and writes the answers to `/output/<id>.out`, one per line. Verified on the public sample (3, 1, 5), 1,000 random small cases against a brute-force DP, and 50,000-element cases well inside the time cap.
