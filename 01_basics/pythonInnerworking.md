Python inner working


python chai.py

code => (Byte code) (mostly hidden rehta ha) => Python VM (Virtual machine)

1. compile to Byte code (low level & Platform Independent)
2. Byte Code runs faster
3. .pyc --> complied python (frozen Binaries)
4. __pycache__   

Source change & Python Version
    hello_chai.cpython-313.pyc (due to diffing algo)

-> Works only for implemented files
-> not for top level files


---------------------Python Virtual Machine--------------------
1. code loop to iterate byte code
2. Run time engine
3. Also known as python interpreter

Byte code is not machine code
-> Python specific interpretation
-> cpython(standard implementation), jpython, IronPython, stackless, PyPy