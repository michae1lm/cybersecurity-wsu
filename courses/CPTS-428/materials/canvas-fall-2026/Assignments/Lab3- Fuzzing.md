# Lab3: Fuzzing

**Due:** 2026-10-09 23:59

## Lab 3 — Fuzzing

Due Friday, October 9, 11:59 pm · 5% of the course grade

Your goal is to build a useful fuzzer for a small C parsing library, find and explain a memory-safety bug, and verify a fix.

### Target

`libtarget.tar.gz` contains source code, a build script, a README, and a seed corpus. The library contains at least one memory-safety defect.

### Tasks

1. Read the source code first.  
   Identify the parsing entry points and the functions that receive attacker-controlled input.
2. Write a libFuzzer harness.  
   Implement `LLVMFuzzerTestOneInput` so that the fuzzer turns its byte buffer into meaningful calls to the library. Your harness should:
   - Reach interesting parsing code rather than stopping at an early validation check.
   - Free memory it allocates.
   - Exercise one or more useful entry points.
3. Build with sanitizers.  
   `-fsanitize=fuzzer,address,undefined`  
   libFuzzer is part of clang, not gcc, so install it first: `sudo apt install -y clang`.  
   Build the library with `fuzzer-no-link` and your harness with `fuzzer`, so libFuzzer's `main` is added once and not twice.
4. Create a seed corpus.  
   Start from the four valid files in `seeds/` and add your own. Record the coverage libFuzzer reports on its first execution with and without them.
5. Run a fuzzing campaign.  
   Record wall-clock time. Expect this run to stop early if it finds something.
6. Triage any crash.  
   Minimize the crashing input, passing the crash file:  
   `./your_harness -minimize_crash=1 <crash-file>`  
   Read the ASan report and identify the source line responsible.
7. Patch the bug and rerun the fuzzer.  
   Confirm that the minimized crash no longer triggers the bug.

### Write-up

Include the following:

1. What happened?  
   Explain the ASan report in your own words: what memory operation failed, what allocation was involved, and how the minimized input reached that code.
2. Root cause  
   Identify the exact line and programming mistake. For example: off-by-one error, missing length check, signed/unsigned conversion, or lifetime error.  
   Do not write only "buffer overflow."
3. Fix and remaining risk  
   Show your patch. Explain whether it fixes the whole class of problem or only this instance. Identify at least one related case an attacker might try next.
4. Coverage  
   Run the fuzzer once with an empty corpus folder and once with your seeds. Report the cov: number libFuzzer prints on its first line each time, and say what the difference means.

If you find no crash, report that honestly. Include your coverage data and explain which code paths your harness likely did not reach.

### CptS 528 Add-on

Also write a harness for a real open-source parser. Suitable targets include `zlib`, `libpng`, `jsmn`, and `tinyxml2`, which generally build cleanly with sanitizers.

You may begin with an existing OSS-Fuzz harness if the project has one. If you do, explain what the harness does and why it uses that entry point.

Report:

- The entry point you chose and why.
- How long you fuzzed, and the final coverage reached.
- How you would handle a crash: how you would decide whether two crashes are the same bug, and how you would prioritize responsible reporting.

You are not required to find a vulnerability. Most of these projects have already been fuzzed continuously for years.

### Submit on Canvas

Submit:

- A PDF containing your write-up and AI Use Appendix.
- Your harness source (one `.c` file), your minimized crash input, and your patch.

### Grading

| Row | What we are looking for |
| --- | --- |
| L1 · Artifact works | Your harness builds against a fresh copy of the library and runs. If you reached the defect, your minimized input reproduces it. |
| L2 · Mechanism | You accurately explain the failure at the appropriate technical level. |
| L3 · Root cause | You identify the specific programming mistake, not just the symptom. |
| L4 · Fix and remaining risk | Your mitigation is correct, and you explain at least one limitation or possible follow-up attack. |

### AI Use

AI use is permitted. End the write-up with a short AI Use Appendix stating which tools you used, what you used them for, and what you changed. Accurate disclosure is not penalized. A missing or false one is an academic-integrity issue.

You are responsible for everything you submit and should be able to explain it in a technical interview.

### Getting Help

Use the Canvas Discussion Board or attend office hours:

- Yuqi Zheng
- Friday, 1:00–3:00 pm and 5:00–6:00 pm
- EME B26 or Zoom

Bring the exact command you ran and its exact output.

[libtarget.tar.gz](../Extracted_Files/libtarget.tar.gz "libtarget.tar.gz")

### Rubric

| Criterion | Points | Rating tiers |
| --- | --- | --- |
| **Crash reproduces** The minimised crash input and the harness that produces it. The grader rebuilds the harness and runs the input to see if the crash reproduces. A submission that found no crash is scored on the harness alone. | 20 | **20**: Complete — Submitted input reproduces the crash.  **15**: No crash found — Harness builds and runs, and the null result is honestly reported.  **5**: Partial — Harness builds and runs, but the submitted crash does not reproduce.  **0**: Not working — Harness does not build. |
| **What the crash is, and coverage** 1. The operation and its size: a read or a write, and how many bytes. 2. The allocation it lands on, how large, and where it came from. 3. How far out of bounds it goes. 4. The call path to the crashing function, in the student’s own words, not the raw ASan dump. 5. The two cov: numbers, with seeds and without, what the gap means, and how long the run took. If there was no crash, answer 1 to 4 with the paths the harness missed. | 20 | **20**: Complete — All five, correct and clearly explained.  **14**: One gap — One of 1 to 4 missing or vague, or the report lightly narrated.  **7**: Attempted — Raw ASan output, “a buffer overflow” and nothing more, or no coverage numbers.  **0**: Absent — No relevant answer. |
| **Root cause** 1. The exact line, or the function it lives in. 2. The error class named, not the symptom. 3. Why the check guards one operation and misses the one right after it. | 20 | **20**: Complete — The line and the error class, correctly explained.  **14**: One gap — Names the category, not the defect.  **7**: Attempted — Points at the wrong line, or blames the fuzzer or memcpy.  **0**: Absent — No relevant answer. |
| **The fix** 1. A patch that is actually a fix, not one that rejects only the crashing input. 2. Whether it fixes this bug or this kind of bug. 3. Where else in the library the same mistake could be. | 20 | **20**: Complete — A working patch, class or instance reasoning, and where else the mistake could appear.  **14**: Gap — A working patch, but no class or instance reasoning.  **7**: Attempt — A patch that only blocks the crashing input, or caps the length at a constant.  **0**: Absent — No relevant answer. |
| **Open source target (528 only)** 528 only. 428 students receive full marks for this row. 1. The entry point chosen, and why. 2. How long the target was fuzzed, and the coverage reached. 3. How the student would tell two crashes apart and decide what to report first. Finding a bug is not required; the search is what is scored. | 20 | **20**: Complete — All three, honestly reported.  **14**: Gap — Ran a fuzzer, thin on method.  **7**: Below — No sustained campaign, or a reused harness left unexplained.  **0**: Absent — No relevant answer. |

[Original exported HTML](Lab3-%20Fuzzing.html)
