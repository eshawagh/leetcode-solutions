# DSA Progress Tracker

**Language:** Python 3
**Goal:** Improve DSA and problem-solving skills during Winter Break 2026.
**Current list:** Arrays & Hashing (9 problems)

---

## Problem Log

| Date | Problem | Difficulty | Pattern | Status |
|---|---|---|---|---|
| 09 Dec 2026 | Two Sum (LeetCode 1) | Easy | Hash Map (also Sorting + Two Pointers) | Completed |
| 10 Dec 2026 | Contains Duplicate (LeetCode 217) | Easy | Hash Set | Completed |
| 14 Dec 2026 | Valid Anagram (LeetCode 242) | Easy | Sorting (canonical form); Frequency Array to implement | Completed |
| 14 Dec 2026 | Group Anagrams (LeetCode 49) | Medium | Hash Map with canonical key | Revisit |

---

## Approaches Explored

| Problem | Approach | Time Complexity | Space Complexity |
|---|---|---|---|
| Two Sum | Brute Force | O(n²) | O(1) |
| Two Sum | Sorting + Two Pointers | O(n log n) | O(n) |
| Two Sum | Hash Map | O(n) average | O(n) |
| Contains Duplicate | Hash Set | O(n) average | O(n) |
| Valid Anagram | Sorting (`sorted(s) == sorted(t)`), **submitted, accepted** | O(n log n) | O(n) |
| Valid Anagram | Frequency Array `[0]*26` (count s, subtract t), **understood, not yet coded** | O(n) | O(1), fixed 26 slots |
| Valid Anagram | Hash Map / `Counter` (for Unicode follow-up) | O(n) | O(k), k = unique characters |
| Group Anagrams | Brute Force: list of groups, compare with each group's first word (my own attempt: 113/130 passed, **TLE**) | O(n² · k log k) | O(n · k) |
| Group Anagrams | Hash Map, key = sorted word | O(n · k log k) | O(n · k) |
| Group Anagrams | Hash Map, key = tuple of 26 letter counts | O(n · k) | O(n · k) |

*n = number of words, k = longest word length.*

---

## Pattern Notes

| Problem | Pattern | Key trick |
|---|---|---|
| Contains Duplicate | Hash Set | Check `seen` before inserting |
| Two Sum | Hash Map (complement) | Look up `target - x`, then store `x` |
| Valid Anagram | Sorting / Frequency Array | Anagrams share one canonical form (sorted letters). Faster: count letters with index `ord(c) - ord('a')`. Early exit if lengths differ |
| Group Anagrams | Hash Map with canonical key | Anagrams share a label (sorted letters), so use a dict to jump straight to the group instead of searching all groups |

**Lesson from today:** If I'm searching through a list for every item, replace the search with a dict lookup.

---

## Status Legend

- **Completed**: Solved, tested and understood.
- **Revisit**: Solved but needs more practice or independent re-solving.
- **Pending**: Not attempted yet.

---

## Arrays & Hashing Checklist (this week: 14–20 Dec)

| # | Problem | Status | Planned day |
|---|---|---|---|
| 217 | Contains Duplicate | Completed | Done |
| 1 | Two Sum | Completed | Done |
| 242 | Valid Anagram | Completed | Done (14 Dec) |
| 49 | Group Anagrams | Revisit | 14 Dec, redo on Fri 18 |
| 347 | Top K Frequent Elements | Pending | Tue 15 |
| 238 | Product of Array Except Self | Pending | Tue 15 |
| 128 | Longest Consecutive Sequence | Pending | Wed 16 |
| 36 | Valid Sudoku | Pending | Wed 16 |
| 659 | Encode and Decode Strings | Pending | Thu 17 |

---

## Weekly Reflection

### Week 1 (9–15 December)
- **Problems solved:** 4 (Two Sum, Contains Duplicate, Valid Anagram, Group Anagrams)
- **Patterns learned:** Sorting, Two Pointers, Hash Sets, Hash Maps, Canonical Keys (sorted letters), Frequency Arrays (understood, not yet coded).
- **Challenges:** Understanding how sorting changes original indices and how to preserve them. Python syntax slips (`=` vs `==`, missing `:`, indentation, `True`/`False` capitalization). Not tracing code by hand before submitting. My brute-force Group Anagrams hit Time Limit Exceeded, so I learned to spot O(n²) searches.
- **What I need to revise:** Dictionary lookups, complement logic, pointer movement, `ord(c) - ord('a')` mapping, and why a dict key must be a string or tuple (not a list).

### Week 2 (16–22 December)
- **Problems solved:**
- **Patterns learned:**
- **Biggest challenge:**
- **What I need to revise:**

### Week 3 (23–27 December)
- **Problems solved:**
- **Patterns learned:**
- **Biggest challenge:**
- **What I need to revise:**

---

## Problems to Revisit

| Problem | Reason for Revisiting | Re-solved Independently? |
|---|---|---|
| Two Sum | Practise implementing the Hash Map approach without referring to notes | Yes |
| Valid Anagram | Submitted the O(n log n) sorting version; code the O(n) frequency-array version too | Yes |
| Group Anagrams | Needed the solution; retype the dict version from memory and submit | No |