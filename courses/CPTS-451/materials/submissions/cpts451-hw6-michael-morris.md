Michael Morris | 11922797

1.)
Recommended indexes
a. Prof(age): Clustered B+ tree index. Query 2 uses an age range, so a B+ tree supports ordered range
searching. Clustering keeps qualifying professor records on nearby pages and reduces data-page I/O.
b. Prof(specialty): Unclustered hash index. Query 1 uses equality on specialty, and specialty is highly
selective. After retrieving the few matching professors, test sex directly. Adding sex to the index is
unnecessary because sex has only two common values.
c. Prof(ssno): Use the existing unique primary-key index; an unclustered hash index is ideal for exact lookups.
It supports the chairperson lookups in Queries 3 and 5. Do not create a duplicate index if the DBMS
already indexes the primary key.
d. Dept(did): Use the existing unique primary-key index; an unclustered hash index is ideal for exact lookups.
Query 2 uses Prof.dept_did to retrieve each matching department by did.
e. Dept(num_majors): Clustered hash index. Query 3 uses equality on num_majors and returns department
information. Clustering groups departments with the same value, reducing page reads when several
departments match.
f. Dept(budget): Unclustered B+ tree index. Query 4 asks for MIN(budget). Because a B+ tree is ordered, the
minimum is found at the leftmost leaf. Clustering is unnecessary because only the minimum value is
needed.

No additional indexes
• Prof.sex: Do not index by itself because it has very low selectivity.
• Prof.dept_did: No separate index is needed for this workload; Query 2 first finds professors by age and
then uses the Dept.did primary-key index.
• Dept.chair_ssno: No separate index is needed because Query 5 requests every chair. Scan Dept once and
use the Prof.ssno primary-key index for each chair.
• Hash indexes: Do not use hashing for age ranges or MIN(budget), because hashing does not preserve order.

Query access plans
1. Use the unclustered hash index on Prof.specialty, retrieve the few matching professors, and test sex.
2. Use the clustered B+ tree on Prof.age to scan the requested age interval. For each qualifying professor, use
Dept.did to retrieve the department.
3. Use the clustered hash index on Dept.num_majors. For each matching department, use Prof.ssno to retrieve
the chairperson name.
4. Follow the B+ tree on Dept.budget to the leftmost leaf and return the first budget value.
5. Scan Dept to obtain all chair_ssno values, then use the Prof.ssno primary-key index to retrieve each
professor.

2.)
Common work
Record size: 4 attributes × 40 bytes = 160 bytes
Usable bytes per page: 16,008 - 8 = 16,000 bytes
Records per page: floor(16,000 / 160) = 100 records/page
Original data pages: 100,000 / 100 = 1,000 pages
Range selectivity: (25,700 - 100) / (204,900 - 100) = 25,600 / 204,800 = 0.125 = 12.5%
Qualifying records: 0.125 × 100,000 = 12,500 records
All costs are measured in page I/Os. Reading n pages costs nD.
Page 1

Michael Morris | 11922797

a.) Student stored as a heap file
i. File scan: Read all 1,000 heap pages. Cost = 1,000D.
ii. Equality search, sid = 25700: The heap is unordered. A successful search reads about half the file on
average: 1,000 / 2 = 500 pages. Cost = 500D average; 1,000D worst case.
iii. Range search, sid <= 25700: Although only 12.5% of records qualify, the heap is unordered, so every
page must be inspected. Cost = 1,000D.

b.) Clustered B+ tree on sid, Alternative 1
Physical data/leaf pages: 1.5 × 1,000 = 1,500 pages
Tree height: 3
Qualifying clustered pages: ceil(0.125 × 1,500) = ceil(187.5) = 188 pages
i. File scan: Alternative 1 stores data records in the leaf pages. Read all 1,500 leaf/data pages. Cost =
1,500D.
ii. Equality search, sid = 25700: Traverse the height-3 tree to the leaf containing the record. No separate
data-page fetch is required. Cost = 3D.
iii. Range search, sid <= 25700: Traverse the tree, then scan the 188 qualifying clustered leaf/data pages in
key order. Cost = 3D + 188D = 191D.

c.) Unclustered B+ tree on sid, Alternative 3
Leaf entry size: sid key (40 bytes) + RID (8 bytes) = 48 bytes
Entries per full index page: floor(16,000 / 48) = 333 entries/page
Sequential leaf pages: ceil(100,000 / 333) = 301 pages
Leaf pages at 67% occupancy: ceil(1.5 × 301) = 452 pages
Leaf pages for the 12.5% range: ceil(0.125 × 452) = 57 pages
i. File scan: The base heap file still has 1,000 pages. Scan the heap rather than the unclustered index. Cost =
1,000D.
ii. Equality search, sid = 25700: Traverse 3 index levels, obtain the RID, and fetch the one data page. Cost
= 3D + 1D = 4D.
iii. Range search, sid <= 25700: Traverse the tree, scan about 57 index leaf pages, and follow 12,500
unclustered RIDs. Standard one-random-I/O-per-match estimate: 3 + 57 + 12,500 = 12,560D. Because this
exceeds a heap scan, the best plan is a 1,000D file scan.

Final answers
Organization
Heap file
Clustered B+ tree, Alt. 1

File scan
1,000D
1,500D

Equality
500D average
3D

Unclustered B+ tree, Alt. 3

1,000D

4D

Page 2

Range sid <= 25700
1,000D
191D
12,560D by index; 1,000D
best plan
