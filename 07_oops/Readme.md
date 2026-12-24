# 🚗 OOP: Building the Car Showroom

> **The idea in one line:** a **class** is a blueprint, and an **object** is the actual thing built from it. One `Car` blueprint can build a Toyota, a Tata Punch and a Tesla.

---

## 📂 What's in This Folder

| File | What it is |
|---|---|
| `questions.md` | 10 OOP problems, all built around a `Car` |
| `01_solutions.py` | Each solution, built up step by step (the earlier steps are commented out) |

| # | Problem | Concept |
|---|---|---|
| 1 | `Car` with brand and model | Class, object, `__init__`, `self` |
| 2 | `full_name()` method | Instance methods |
| 3 | `ElectricCar` with a battery | Inheritance, `super()` |
| 4 | Private brand + getter | Encapsulation |
| 5 | Different `fuel_type()` for each class | Polymorphism |
| 6 | Count the cars created | Class variables |
| 7 | General description | `@staticmethod` |
| 8 | Read-only model | `@property` |
| 9 | Is a Tesla a `Car`? | `isinstance()` |
| 10 | `Battery` + `Engine` | Multiple inheritance |

---

## 🧠 The Mental Model

```python
class Car:                                   # 📐 blueprint
    def __init__(self, brand, model):        # 🏭 runs when a car is built
        self.brand = brand                   # 🏷️ data stored on THIS car
        self.model = model

    def full_name(self):                     # 🔧 something a car can do
        return f"{self.brand} {self.model}"

my_car = Car("Toyota", "Corolla")            # 🚗 an actual car (object)
my_car.full_name()                           # 'Toyota Corolla'
```

| Term | Meaning | Showroom version |
|---|---|---|
| **Class** | A blueprint | The design drawing of a car |
| **Object / instance** | A thing built from the class | The actual car on the floor |
| **`__init__`** | The constructor, run when an object is created | The assembly line |
| **`self`** | "This particular object" | *This* car, not just any car |
| **Attribute** | Data stored on the object (`self.brand`) | Colour, model, brand |
| **Method** | A function defined in the class | Start, honk, brake |

💡 `my_car.full_name()` is really `Car.full_name(my_car)`. Python passes the object in as `self` automatically.

---

## 🧬 1. Inheritance: Don't Repeat the Blueprint

```python
class ElectricCar(Car):                       # ElectricCar IS A Car
    def __init__(self, brand, model, battery_size):
        super().__init__(brand, model)        # let Car set brand and model
        self.battery_size = battery_size      # add the new part

my_tesla = ElectricCar("Tesla", "Model S", "85KWH")
my_tesla.full_name()                          # ✅ inherited from Car
```

🚗 An electric car is still a car. It **reuses** everything from `Car` and **adds** a battery.

`super()` means *"call the parent class's version"*. Without it, `brand` and `model` would never be set.

---

## 🔒 2. Encapsulation: Hide the Engine

```python
class Car:
    def __init__(self, brand, model):
        self.__brand = brand          # double underscore = "private"

    def get_brand(self):              # a controlled way in
        return self.__brand + " !"

my_car.__brand       # ❌ AttributeError
my_car.get_brand()   # ✅ 'Tata !'
```

🚗 You drive a car with the **steering wheel and pedals**. You don't touch the engine wiring directly.

🧠 Python doesn't truly lock it away. `__brand` is quietly renamed to `_Car__brand` (this is called *name mangling*). Python's attitude is *"we're all adults here"*. One underscore `_brand` means *"please don't touch"*; two underscores make it harder to do by accident.

---

## 🎭 3. Polymorphism: Same Question, Different Answers

```python
class Car:
    def fuel_type(self):
        return "Petrol or Diesel"

class ElectricCar(Car):
    def fuel_type(self):              # overrides the parent's version
        return "Electric Charge"

for car in [Car("Tata", "Punch"), ElectricCar("Tesla", "S", "89KWH")]:
    print(car.fuel_type())            # each car answers in its own way
```

🚗 Ask every car *"What do you run on?"*. You use the **same method name** and get a **different answer** from each kind of car. The calling code doesn't need to know which kind it has.

---

## 📊 4. Class Variables: Shared by All

```python
class Car:
    total_car = 0                     # 🏢 belongs to the CLASS

    def __init__(self, brand, model):
        Car.total_car += 1            # every new car adds 1

Car("Tata", "Punch")
ElectricCar("Tesla", "Model S", "89KWH")
Car.total_car                         # 2
```

| Instance variable (`self.brand`) | Class variable (`Car.total_car`) |
|---|---|
| Each car has its **own** value | **One** value shared by all cars |
| The car's paint colour | The showroom's sales counter |

⚠️ Update it through the class name (`Car.total_car += 1`). `self.total_car += 1` creates a separate copy on that one object, and the shared counter isn't updated.

---

## 🧰 5. `@staticmethod` and `@property`

```python
class Car:
    @staticmethod
    def general_desc():               # no self: doesn't need any car's data
        return "Cars are means of transport"

    @property
    def model(self):                  # read like an attribute
        return self.__model
```

```python
Car.general_desc()       # ✅ call it on the class
my_car.general_desc()    # ✅ also works on an object
my_car.model             # ✅ 'Punch'  (no parentheses!)
my_car.model = "XUV"     # ❌ AttributeError: no setter, so it's read-only
```

| Decorator | First parameter | Use when |
|---|---|---|
| (none) instance method | `self` | You need **this object's** data |
| `@classmethod` | `cls` | You need the **class**, e.g. for alternative constructors |
| `@staticmethod` | nothing | A helper that's related to the class but needs no data from it |
| `@property` | `self` | You want a **read-only** or computed attribute |

---

## 🔍 6. `isinstance()`

```python
my_tesla = ElectricCar("Tesla", "Model S", "89KWH")
isinstance(my_tesla, ElectricCar)   # True
isinstance(my_tesla, Car)           # True ✅ (a child IS A parent)
```

---

## 🧩 7. Multiple Inheritance

```python
class Battery:
    def battery_info(self): return "This is Battery"

class Engine:
    def engine_info(self): return "This is Engine"

class ElectricCarTwo(Engine, Battery, Car):
    pass

t = ElectricCarTwo("Tesla", "Model S")
t.battery_info()     # from Battery
t.engine_info()      # from Engine
t.full_name()        # from Car
```

🧠 **Method Resolution Order (MRO):** when two parents have a method with the same name, Python searches **left to right** through the parent list. You can see the order with:
```python
ElectricCarTwo.__mro__
# (ElectricCarTwo, Engine, Battery, Car, object)
```

---

## 🏛️ The Four Pillars at a Glance

| Pillar | One-liner | In this folder |
|---|---|---|
| **Encapsulation** | Hide the internals, expose a clean interface | `__brand` + `get_brand()` |
| **Inheritance** | Reuse a parent's code | `ElectricCar(Car)` |
| **Polymorphism** | Same method name, different behaviour | `fuel_type()` |
| **Abstraction** | Show *what* it does, hide *how* | `full_name()` hides the formatting |

---

## ⚠️ Common Mistakes

1. **Forgetting `self`**: `def full_name():` gives `TypeError: takes 0 positional arguments but 1 was given`.
2. **Forgetting `super().__init__()`**: the parent's attributes are never set.
3. **`self.counter += 1` for a shared counter**: creates a per-object copy instead. Use `ClassName.counter`.
4. **A mutable class variable**: `items = []` at class level is shared by **every** object.
5. **Calling a property with parentheses**: `my_car.model()` fails. Write `my_car.model`.

---

## 🎯 Key Takeaways

- **Class = blueprint, object = the real thing.** `__init__` builds it, and `self` is *this* object.
- **Inheritance** reuses code. `super()` calls the parent.
- **Encapsulation** hides internals (`__private`). **Polymorphism** = same method, different behaviour.
- **Class variables** are shared by all objects. **Instance variables** belong to one object.
- `@staticmethod` needs no object data. `@property` makes a read-only attribute.

> 🚗 *Design the blueprint once, and the showroom fills itself.*
