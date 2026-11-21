Immutable Data types: Integer
                      floating-point number
                      Booleans
                      Strings
                      Tuples
                      Frozen Set
                      Bytes

Mutable Data types:   List
                      Set
                      Dictionary
                      ByteArray
                      Array
                      

Immuatble:  litteral meaning: Cannot change
            username = "Jeet"
            print(username) => Jeet

            username = "Yadav"
            print(username) => Yadav

            as we know strings are immutable, but here the value of username has changed, why this happened

            variable username =>  In memory -> a space is allocated to username
            user now pointing to username: But this do not happened in python

            This is because of internal working of python
            whenever a variable is created 
            username = "Jeet" 

            In memory -> a space is created and it stores the value of variable 
            in our case -> "Jeet" -> now username is pointing to "Jeet" this is we can say reference to String "Jeet"
            now another value is passed to username = "Yadav"
            again a place is allocated in memory to string "Yadav"
            now in this case username is pointing/reference to "Yadav"

            That is why above thing happened

            x = 10
            print(x) => 10
            y = x
            print(y) => 10
            x = 15
            print(x) => 15
            y = x
            print(y) => 10

            In the above case -> a memory is created a stored the value of 10, 
            now x is referncing/pointing to 10
            when we passed x to y -> that mean now Y(referncing/pointing) -> 10
            now we have changed val of x = 15 -> now x(referncing/pointing) -> 15
            but Y still points to -> 10
                      