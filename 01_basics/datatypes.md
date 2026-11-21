# Object Types / Data Types

- Number : 1234, 3.1415, 3+4j, 0b111, Decimal(), Fraction()
- String : 'spam',"Bob's", b'a\x01c', u'sp\xc4m'
- List : [1, [2,'three], 4.5], list(range(10))
- Tuple: (1,'spam', 4, 'U'), tuple('spam'), namedtuple
- Dictionary: {'food': 'spam', 'taste': 'yum'}, dict(hours=10)
- Set : set('abc'),{'a','b','c'}
- File : open('filename.txt'), open(r'C:\ham.bin', 'wb')
- Boolean : True, False
- None : None (empty)
- Function, modules, classes

- Advance: Decorators, Generators, Iterators, MetaProgramming

Internal working of python for mutable and immutable

> > > a = 3 Memory -> place assign hua jo number type ka ha a -----> 3
> > > a = 'chaiaurcode' string k liye different place assign hua a ------> 'chaiaurcode'
> > > a
> > > 'chaiaurcode'
> > > a = 5 a ------> 5
> > > b = 2 b --------> 2
> > > b
> > > 2
> > > a = a + 2 a = 5 + 2 = 7
> > > a memory me 7 ek new place pr add hua ha a --------> 7

------------------List (Mutable)--------------------

> > > listOne = [1,2,3,4] --> listOne ----->[1,2,3,4]
> > > listTwo = listOne listTwo ------> same as listOne
> > > listOne
> > > [1, 2, 3, 4]
> > > listTwo
> > > [1, 2, 3, 4]
> > > -- Mutable case - currently pointing to same memory space
> > > listOne[0] = 35
> > > listOne
> > > [35, 2, 3, 4]
> > > listTwo
> > > [35, 2, 3, 4]
