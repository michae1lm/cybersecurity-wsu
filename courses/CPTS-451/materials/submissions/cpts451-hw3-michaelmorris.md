CptS 451 – Homework 3 Relational Algebra Michael Morris

1.  Find all distinct parts supplied by Pullman stores. Return pids.

πpid(σcity=‘Pullman’(Suppliers) ⋈ Catalog)

------------------------------------------------------------------------

2.  Find the suppliers in Pullman who supply a yellow part for less than
    $11. Return sids and names.

πsid,sname( σSuppliers.city=‘Pullman’ ∧ color=‘yellow’ ∧ price<11
((Suppliers ⋈ Catalog) ⋈ Parts) )

------------------------------------------------------------------------

3.  Find all parts which are provided by some supplier but were never
    ordered. Return pids and names.

πpid,pname(Parts ⋈ Catalog)

πpid,pname(Parts ⋈ Orders)

------------------------------------------------------------------------

4.  Find all customers who ordered one of the products that Andy
    ordered. Return names, cities, and pids.

AndyParts := πpid( σcname=‘Andy’(Customers) ⋈ Orders )

πcname,city,pid( (Customers ⋈ Orders) ⋈ AndyParts )

------------------------------------------------------------------------

5.  Find the suppliers who have received orders from customers who live
    in the city where that supplier is located.

πsid,sname,Suppliers.city( σCustomers.city=Suppliers.city ((Customers ⋈
Orders) ⋈ Suppliers) )

------------------------------------------------------------------------

6.  Find customers who ordered more than 2 items from a single supplier.
    Return customer names, supplier sids, and number of items.

πcname,sid,numItems( Customers ⋈ σnumItems≥3(
γcid,sid,SUM(qty)→numItems(Orders) ) )

------------------------------------------------------------------------

7.  Find the customer cids who paid more than $20 on green parts.

GreenOrders := σcolor=‘green’(Orders ⋈ Parts ⋈ Catalog)

πcid( σtotal>20( γcid,SUM(price*qty)→total(GreenOrders) ) )

------------------------------------------------------------------------

8.  Find the parts supplied by at least 3 different suppliers. Return
    pid, pname, and color.

πpid,pname,color( Parts ⋈ σnumSuppliers≥3(
γpid,COUNT(sid)→numSuppliers(Catalog) ) )

------------------------------------------------------------------------

9.  For each part in the catalog, find the supplier offering the lowest
    price. Return part name, supplier sid, and price.

C1 := ρC1(pid1,sid1,price1)(Catalog)

C2 := ρC2(pid2,sid2,price2)(Catalog)

Higher := πpid1,sid1,price1( σpid1=pid2 ∧ price1>price2(C1 × C2) )

Lowest := πpid,sid,price(Catalog) - Higher

πpname,sid,price( Parts ⋈ Lowest )

------------------------------------------------------------------------

10. Find the number of suppliers in each city.

γcity,COUNT(sid)→numSupplier(Suppliers)
