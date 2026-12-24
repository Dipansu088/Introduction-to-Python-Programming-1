# Initialize a tuple of strings, create a new tuple containing only those strings whose length is greater than 4.

t=('dipansu','monu','aduuuu','susu','goudaa','ball')
# t1=tuple(x for x in t if len(x)>4)
# print(t1)

t1=()
for i in t:
    if len(i)>4:
        t1=t1+(i,)
print(t1)