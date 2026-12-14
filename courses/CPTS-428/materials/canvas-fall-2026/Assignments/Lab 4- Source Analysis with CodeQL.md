# Lab 4: Source Analysis with CodeQL

**Due:** 2026-11-06 23:59

## Source Analysis with CodeQL

Fuzzing finds bugs by executing code. Static analysis looks for bugs without running the code.

This lab is about understanding what a static analyzer actually tells you and what it misses.

---

### Your Target

libtiff 4.0.6, at commit `5612707c086cda76319552a0a2afeddcfa67d1b3`.

The vulnerability is CVE-2016-3990, a heap buffer overflow in `horizontalDifference8` in libtiff/tif\_pixarlog.c, reachable through a crafted TIFF file passed to `tiffcp`. It was fixed in libtiff 4.0.7 by upstream commit `6a4dbb07ccf92836bb4adac7be4575672d0ac5f1`.

You are given the CVE on purpose. The goal is not to discover where the bug is. The goal is to understand what the tool reports, what it misses, and why.

### What to Do

#### 1. Get the CodeQL database

Download the prebuilt database from Canvas, or build it yourself:

```
git clone https://gitlab.com/libtiff/libtiff.git
cd libtiff
git checkout 5612707c086cda76319552a0a2afeddcfa67d1b3

curl -o config/config.guess 'https://git.savannah.gnu.org/cgit/config.git/plain/config.guess'
curl -o config/config.sub 'https://git.savannah.gnu.org/cgit/config.git/plain/config.sub'

./configure --disable-shared
codeql database create db --language=cpp --command="make -j4"
```

You need the zlib and libjpeg development headers installed before building. The two `curl` commands replace outdated configuration files that do not recognize arm64, which can cause `configure` to fail on Apple Silicon Macs.

Building the database yourself is optional. The focus of this lab is the analysis.

#### 2. Run the built-in query pack

```
codeql database analyze db \
  codeql/cpp-queries:codeql-suites/cpp-security-extended.qls \
  --format=csv --output=results.csv
```

You should get 127 alerts. Note that `results.csv` has more lines than that, because some alert messages span several lines. Count rows, not lines.

If your count differs, check your database configuration. The PixarLog code is compiled only when zlib is available, and that is where this vulnerability lives. Make sure your database matches the expected configuration before continuing.

#### 3. Open the source and the patch

You will need libtiff’s source and the upstream patch to answer the questions below. Clone the repository at the commit above even if you downloaded the prebuilt database.

Then answer the three questions in the next section.

### Write-up

Your report should address the following three questions.

#### **1. The triage**

The output contains eight distinct rules. Build a table in your PDF with one row per rule:

| Rule | Alerts | Where they are | Verdict | Why |
| --- | --- | --- | --- | --- |

- Rule: you may shorten the name as long as it stays unambiguous.
- Where they are: which directories or files. `tools/` and `libtiff/` are different answers.
- Verdict: real defect, noise, or unsure. All three are acceptable answers.
- Why: one sentence. For example: the flagged value is a filename the user typed on the command line. Or: the flagged lines are all one macro expanding inside a single function.

Classify all eight rules. You do not have to open every individual alert. Look at enough of each group to justify one verdict for the group, and say so if a group is mixed.

Then answer this: one rule produces many alerts inside a single file, on consecutive lines. Name the rule and the file, open those lines, and explain what in the source code generates the cluster.

#### **2. Why CodeQL missed the vulnerability**

CVE-2016-3990 is not in the output. Answer a, b and c.

**a**. CodeQL only marks a value as attacker-controlled when it comes from an entry point the tool already knows about. List the ones it recognises for C by default. The query help page for any of the taint-based rules in your table names them.

**b**. Open libtiff/tiffiop.h and find the `TIFFReadFile` macro, then open libtiff/tif\_open.c:138. Quote the macro. Explain, in two or three sentences, why a call through it does not match anything on your list from (a), and what follows from that for every byte that came out of a TIFF file.

**c**. Open the upstream patch and `PixarLogSetupEncode` in libtiff/tif\_pixarlog.c. One function allocates a buffer; a different function writes into it without checking. Name both functions, give the expression each one uses for its size, and say why none of the eight rules in your table could have compared the two.

Then one sentence: how many alerts point at `horizontalDifference8`, and what would a reviewer working only from this report have concluded about libtiff?

#### **3. What would detect it**

- The missing check. You named the two quantities in 2(c). Write the comparison that should have been there, as one line of C, and say which function it belongs in. Compare yours to the upstream patch and say whether they match.
- What the analyzer would need. Pick one and make it concrete: a new taint source (which function or field, and which buffer becomes tainted), a new query (what it compares against what, across which two functions), or an extension to one of the eight rules (name it, say what you would add).

You do not have to write CodeQL. You have to state what your query would assert, precisely enough that someone else could implement it.

### Submission

Submit two files on Canvas:

1. A PDF containing your write-up, your triage table, the exact commands you ran, and your AI Use Appendix.
2. `results.csv`, uploaded as a separate file.

### Grading

| Category | What We Are Looking For |
| --- | --- |
| L1 · Artifact works (25 pts) | Your `results.csv` matches the expected output for the database, and the commands in your PDF reproduce it. This will be checked mechanically. |
| L2 · Triage (25 pts) | Alerts are correctly grouped and classified, with supporting reasoning. The repeated group is identified and explained. |
| L3 · Why CodeQL missed it (25 pts) | All three parts of question 2, each naming specific code, plus the count of alerts pointing at the vulnerable function. |
| L4 · What would detect it (25 pts) | The missing check is written correctly as a line of C and compared to the upstream patch, and you say what the analyzer would need to detect it. |

### Using AI

AI tools are permitted and expected.

End your write-up with a short AI Use Appendix describing which tools you used, what you used them for, and what you verified or changed.

Accurate disclosure will never be penalized. Missing or false disclosure is an academic integrity issue.

You must be able to explain any part of your submission when asked.

[libtiff-4.0.6-cpp.zip](../Extracted_Files/libtiff-4.0.6-cpp-1.zip "libtiff-4.0.6-cpp.zip")

[Original exported HTML](Lab%204-%20Source%20Analysis%20with%20CodeQL.html)
