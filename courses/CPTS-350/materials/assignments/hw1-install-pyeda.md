# hw1: install pyeda

**Due:** 2026-08-31 23:59

<div>

a\. install pyeda (see my announcement),

b\. pls modify the following python code and make sure it goes through: 

(you may want to read the docs at https://pyeda.readthedocs.io/en/latest/bdd.html#satisfiability Links to an external site.)

<div>

<div>

from pyeda.inter import \*

</div>

<div>

def main():

</div>

<div>

         f = expr("a & b \| a & c \| b & c")

</div>

<div>

         f = expr2bdd(f)

</div>

<div>

         you need write a line to print out the result of list(f.satisfy_all())

</div>

<div>

 

</div>

<div>

<div>

<div>

if \_\_name\_\_ == "\_\_main\_\_":  
main()

</div>

<div>

you will turn in the screen shot of your running result.

</div>

</div>

</div>

</div>

</div>
