**Name: Michael Morris**

**Student Number: 11922797**

**1(a)**

> DROP TABLE IF EXISTS MySales;  
>   
> CREATE TABLE MySales (  
> pname VARCHAR(20) NOT NULL,  
> discount VARCHAR(4) NOT NULL,  
> month CHAR(3) NOT NULL,  
> price INTEGER NOT NULL  
> );  
>   
> COPY MySales (pname, discount, month, price)  
> FROM 'C:/Users/morik/Downloads/mySalesData.csv'  
> WITH (FORMAT csv, HEADER false, DELIMITER ',');  
>   
> SELECT COUNT(\*) AS total_rows  
> FROM MySales;

Result: 426 rows.

**1(b)**

**Functional dependencies found:**

|     | **Functional dependency**          |
|-----|------------------------------------|
| 1   | pname -\> price                    |
| 2   | month -\> discount                 |
| 3   | (pname, discount) -\> price        |
| 4   | (pname, month) -\> price           |
| 5   | (pname, month) -\> discount        |
| 6   | (month, price) -\> discount        |
| 7   | (pname, discount, month) -\> price |
| 8   | (pname, month, price) -\> discount |

**Minimal cover: { pname -\> price, month -\> discount }**

**pname -\> price**

> SELECT pname  
> FROM MySales  
> GROUP BY pname  
> HAVING COUNT(DISTINCT price) \> 1;

Result: 0 rows. The dependency holds.

**month -\> discount**

> SELECT month  
> FROM MySales  
> GROUP BY month  
> HAVING COUNT(DISTINCT discount) \> 1;

Result: 0 rows. The dependency holds.

**(pname, discount) -\> price**

> SELECT pname, discount  
> FROM MySales  
> GROUP BY pname, discount  
> HAVING COUNT(DISTINCT price) \> 1;

Result: 0 rows. The dependency holds.

**(pname, month) -\> price**

> SELECT pname, month  
> FROM MySales  
> GROUP BY pname, month  
> HAVING COUNT(DISTINCT price) \> 1;

Result: 0 rows. The dependency holds.

**(pname, month) -\> discount**

> SELECT pname, month  
> FROM MySales  
> GROUP BY pname, month  
> HAVING COUNT(DISTINCT discount) \> 1;

Result: 0 rows. The dependency holds.

**(month, price) -\> discount**

> SELECT month, price  
> FROM MySales  
> GROUP BY month, price  
> HAVING COUNT(DISTINCT discount) \> 1;

Result: 0 rows. The dependency holds.

**(pname, discount, month) -\> price**

> SELECT pname, discount, month  
> FROM MySales  
> GROUP BY pname, discount, month  
> HAVING COUNT(DISTINCT price) \> 1;

Result: 0 rows. The dependency holds.

**(pname, month, price) -\> discount**

> SELECT pname, month, price  
> FROM MySales  
> GROUP BY pname, month, price  
> HAVING COUNT(DISTINCT discount) \> 1;

Result: 0 rows. The dependency holds.

**Rejected candidate checks:**

> SELECT 'pname -\> discount' AS candidate, COUNT(\*) AS violation_groups  
> FROM (SELECT pname FROM MySales GROUP BY pname HAVING COUNT(DISTINCT discount) \> 1) q  
> UNION ALL  
> SELECT 'pname -\> month', COUNT(\*)  
> FROM (SELECT pname FROM MySales GROUP BY pname HAVING COUNT(DISTINCT month) \> 1) q  
> UNION ALL  
> SELECT 'discount -\> pname', COUNT(\*)  
> FROM (SELECT discount FROM MySales GROUP BY discount HAVING COUNT(DISTINCT pname) \> 1) q  
> UNION ALL  
> SELECT 'discount -\> month', COUNT(\*)  
> FROM (SELECT discount FROM MySales GROUP BY discount HAVING COUNT(DISTINCT month) \> 1) q  
> UNION ALL  
> SELECT 'discount -\> price', COUNT(\*)  
> FROM (SELECT discount FROM MySales GROUP BY discount HAVING COUNT(DISTINCT price) \> 1) q  
> UNION ALL  
> SELECT 'month -\> pname', COUNT(\*)  
> FROM (SELECT month FROM MySales GROUP BY month HAVING COUNT(DISTINCT pname) \> 1) q  
> UNION ALL  
> SELECT 'month -\> price', COUNT(\*)  
> FROM (SELECT month FROM MySales GROUP BY month HAVING COUNT(DISTINCT price) \> 1) q  
> UNION ALL  
> SELECT 'price -\> pname', COUNT(\*)  
> FROM (SELECT price FROM MySales GROUP BY price HAVING COUNT(DISTINCT pname) \> 1) q  
> UNION ALL  
> SELECT 'price -\> discount', COUNT(\*)  
> FROM (SELECT price FROM MySales GROUP BY price HAVING COUNT(DISTINCT discount) \> 1) q  
> UNION ALL  
> SELECT 'price -\> month', COUNT(\*)  
> FROM (SELECT price FROM MySales GROUP BY price HAVING COUNT(DISTINCT month) \> 1) q  
> UNION ALL  
> SELECT '(pname, discount) -\> month', COUNT(\*)  
> FROM (SELECT pname, discount FROM MySales GROUP BY pname, discount  
> HAVING COUNT(DISTINCT month) \> 1) q  
> UNION ALL  
> SELECT '(discount, price) -\> pname', COUNT(\*)  
> FROM (SELECT discount, price FROM MySales GROUP BY discount, price  
> HAVING COUNT(DISTINCT pname) \> 1) q  
> UNION ALL  
> SELECT '(discount, price) -\> month', COUNT(\*)  
> FROM (SELECT discount, price FROM MySales GROUP BY discount, price  
> HAVING COUNT(DISTINCT month) \> 1) q  
> UNION ALL  
> SELECT '(month, price) -\> pname', COUNT(\*)  
> FROM (SELECT month, price FROM MySales GROUP BY month, price  
> HAVING COUNT(DISTINCT pname) \> 1) q;

| **Candidate**               | **Violation groups** |
|-----------------------------|----------------------|
| pname -\> discount          | 36                   |
| pname -\> month             | 36                   |
| discount -\> pname          | 3                    |
| discount -\> month          | 3                    |
| discount -\> price          | 3                    |
| month -\> pname             | 12                   |
| month -\> price             | 12                   |
| price -\> pname             | 9                    |
| price -\> discount          | 9                    |
| price -\> month             | 9                    |
| (pname, discount) -\> month | 108                  |
| (discount, price) -\> pname | 27                   |
| (discount, price) -\> month | 27                   |
| (month, price) -\> pname    | 107                  |

Each rejected candidate returned more than 0 violation groups, so it does not hold. The six nonminimal dependencies listed above follow from pname -\> price or month -\> discount by augmentation. No additional minimal dependency holds in the data.

**Candidate key: (pname, month)**

(pname, month)+ = {pname, month, price, discount}. The dependency pname -\> price adds price, and month -\> discount adds discount. Neither pname nor month alone determines all attributes, so the key is minimal.

> SELECT  
> COUNT(\*) AS total_rows,  
> COUNT(DISTINCT (pname, month)) AS distinct_pairs  
> FROM MySales;

Result: total_rows = 426; distinct_pairs = 426.

**1(c)**

BCNF decomposition: ProductPrice(pname, price), MonthlyDiscount(month, discount), SalesPlan(pname, month).

> DROP TABLE IF EXISTS SalesPlan;  
> DROP TABLE IF EXISTS ProductPrice;  
> DROP TABLE IF EXISTS MonthlyDiscount;  
>   
> CREATE TABLE ProductPrice (  
> pname VARCHAR(20) PRIMARY KEY,  
> price INTEGER NOT NULL  
> );  
>   
> CREATE TABLE MonthlyDiscount (  
> month CHAR(3) PRIMARY KEY,  
> discount VARCHAR(4) NOT NULL  
> );  
>   
> CREATE TABLE SalesPlan (  
> pname VARCHAR(20) NOT NULL,  
> month CHAR(3) NOT NULL,  
> PRIMARY KEY (pname, month),  
> FOREIGN KEY (pname) REFERENCES ProductPrice(pname),  
> FOREIGN KEY (month) REFERENCES MonthlyDiscount(month)  
> );

ProductPrice is in BCNF because pname is its key. MonthlyDiscount is in BCNF because month is its key. SalesPlan is in BCNF because its only nontrivial key dependency has determinant (pname, month). The decomposition is lossless because pname is the key of ProductPrice and month is the key of MonthlyDiscount.

**1(d)**

> INSERT INTO ProductPrice (pname, price)  
> SELECT DISTINCT pname, price  
> FROM MySales;  
>   
> INSERT INTO MonthlyDiscount (month, discount)  
> SELECT DISTINCT month, discount  
> FROM MySales;  
>   
> INSERT INTO SalesPlan (pname, month)  
> SELECT DISTINCT pname, month  
> FROM MySales;  
>   
> SELECT \* FROM ProductPrice ORDER BY pname;  
> SELECT \* FROM MonthlyDiscount ORDER BY month;  
> SELECT \* FROM SalesPlan ORDER BY pname, month;
>
> SELECT 'ProductPrice' AS relation, COUNT(\*) AS tuple_count  
> FROM ProductPrice  
> UNION ALL  
> SELECT 'MonthlyDiscount', COUNT(\*)  
> FROM MonthlyDiscount  
> UNION ALL  
> SELECT 'SalesPlan', COUNT(\*)  
> FROM SalesPlan;

| **Relation**    | **Number of tuples** |
|-----------------|----------------------|
| ProductPrice    | 36                   |
| MonthlyDiscount | 12                   |
| SalesPlan       | 426                  |

**2.1(a)**

**Minimal key: DE**

(DE)+ = {D, E, A, F, B, C} = {A, B, C, D, E, F}. D -\> AF adds A and F, and A -\> BC adds B and C. DE is minimal because D+ does not contain E and E+ does not contain the other attributes.

**2.1(b)**

R is not in BCNF. A -\> BC violates BCNF because A is not a superkey. D -\> AF violates BCNF because D is not a superkey.

Decompose on A -\> BC:

R1(A, B, C)

R2(A, D, E, F)

In R2, D -\> AF still violates BCNF. Decompose R2 on D -\> AF:

R21(D, A, F)

R22(D, E)

Final BCNF decomposition: {R1(A, B, C), R21(D, A, F), R22(D, E)}.

R1 is in BCNF with key A. R21 is in BCNF with key D. R22 is in BCNF with key DE and has no nontrivial projected dependency with a non-superkey determinant. Both decomposition steps are lossless because the common attribute is a key of one relation created at that step.

**2.1(c)**

The decomposition preserves the functional dependencies. A -\> BC is contained in R1, and D -\> AF is contained in R21. Neither dependency requires a join to enforce.

**2.2(a)**

**Minimal keys: ABC and BCD**

(ABC)+ = {A, B, C, D} because ABC -\> D. (BCD)+ = {B, C, D, A} because D -\> A. Both keys are minimal because B and C cannot be derived, and BC alone determines neither A nor D.

**2.2(b)**

S is not in BCNF. ABC -\> D does not violate BCNF because ABC is a key. D -\> A violates BCNF because D is not a superkey.

BCNF decomposition:

S1(D, A)

S2(D, B, C)

S1 is in BCNF with key D. S2 has no nontrivial projected dependency and is therefore in BCNF. The decomposition is lossless because the intersection is D and D -\> A makes D a key of S1.

**2.2(c)**

The decomposition is not dependency preserving. D -\> A is preserved in S1, but ABC -\> D is not contained in either S1 or S2 and must be checked after joining the relations.
