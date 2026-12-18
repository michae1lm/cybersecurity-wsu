# CPTS 355 — Coding Exam 1

Fall 2026. Reconstructed from completed exam screenshots. Submitted solutions omitted; no verified grade supplied.

## Parse height (C++ / Rust)
Return the height of the parse tree (not AST), or -1 if invalid.

Grammar: `E := T '+' E | T; T := digit | '(' E ')'`; digit is one character 0–9.

Count edges: "7" has E -> T -> '7', so its height is 2.
"1+2+3" has deepest path E -> E -> E -> T -> '3', so its height is 4.

Signatures:
```cpp
int parseHeight(std::string input);
```
```rust
pub fn parse_height(input: String) -> i32
```

## XOR primes (C++ / Rust)
Return the length of the longest contiguous block of numbers. Every nonempty contiguous slice inside it must have a prime XOR; return 0 if none exist.

Example: [2, 5, 4] returns 2, since [2, 5] has XORs 2, 5, and 7.

```cpp
unsigned xor_primes(std::vector<unsigned> values);
```
```rust
pub fn xor_primes(values: Vec<u32>) -> usize
```
