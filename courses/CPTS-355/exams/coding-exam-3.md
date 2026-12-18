# CPTS 355 — Coding Exam 3

Fall 2026. Reconstructed from completed exam screenshots. Submitted solutions omitted; no verified grade supplied.

## replace-false.rkt
Given a proper list lst, return a list with each top-level #f replaced by val, in the original order.

```racket
#lang racket
(provide replace-false)

;; Examples:
;; (replace-false '(#f 2 #f) 9)       => '(9 2 9)
;; (replace-false '(0 #t #f) 'empty)  => '(0 #t empty)
;; (replace-false '((#f) #f) '(a b))  => '((#f) (a b))
```

## zero-negatives.rs
Replace negative elements with zero in the given slice.
Return the number of elements changed. Leave existing zeros unchanged.

- [-3, 0, 5, -1] becomes [0, 0, 5, 0], and the function returns 2.
- [0, 6] stays [0, 6] and returns 0.
- [-2, -2] becomes [0, 0] and returns 2.

```rust
pub fn zero_negatives(values: &mut [i32]) -> usize
```
