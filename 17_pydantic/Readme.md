# ☕ Pydantic: The Chai Shop Order Checker

> **The idea in one line:** you describe what your data *should* look like, and Pydantic checks, converts and cleans whatever comes in before your code ever touches it.

---

## 🧠 The Mental Model: The Order Slip

Picture a chai shop where customers hand in **order slips**.

- **Without Pydantic:** the chai wala trusts every slip. One says `quantity: "two"`, another forgets the name, a third asks for `-5` cups. He only finds out something is wrong *while making the chai*, and then the whole order crashes.
- **With Pydantic:** a cashier checks each slip at the counter first. Is the quantity a number? Is the name there? Is it at least 1 cup? Bad slips are sent back **right away** with a clear reason. Good slips reach the kitchen already clean.

The **model** (a class that inherits `BaseModel`) is the printed slip template. **Validation** is the cashier checking it.

```
Raw data (dict / JSON / API body)
        │
        ▼
 ┌──────────────┐   ❌ wrong → ValidationError (with every reason)
 │  Your Model  │──
 └──────────────┘   ✅ right → a clean Python object you can trust
```

---

## 🤔 Why Not Just Use a Normal Class or a `dict`?

| | Plain `dict` | Normal class | Pydantic model |
|---|---|---|---|
| Checks types | ❌ | ❌ | ✅ |
| Converts `"5"` → `5` | ❌ | ❌ | ✅ |
| Clear error messages | ❌ | ❌ | ✅ (lists *every* problem) |
| Nested data | Manual | Manual | ✅ Automatic |
| To dict / JSON | Already a dict | Write it yourself | ✅ `model_dump()` / `model_dump_json()` |

Pydantic is what **FastAPI** uses to check request bodies, and many LLM libraries use it to get structured output. Learning it pays off far beyond this folder.

---

## 📂 What's in This Folder

### `01_basics/`

| File | Concept | What you learn |
|---|---|---|
| `first_model.py` | Your first model | `BaseModel`, type hints, `User(**data)` |
| `product_model.py` | Defaults and required fields | `in_stock: bool = True`, what happens when a field is missing |
| `field_example.py` | Collection types | `List[str]`, `Dict[str, int]`, `Optional[str]` |
| `employee_model.py` | Field constraints | `Field(...)`, `min_length`, `ge` / `le`, `description` |
| `nested_model.py` | Models inside models | `User` holds an `Address`, building from a nested dict |
| `advanced_nested_model.py` | Deep nesting and unions | `Optional[...]`, `List[Union[A, B]]`, City → State → Country |
| `self_reference.py` | A model that holds itself | Comments with replies, `'Comment'` forward reference, `model_rebuild()` |
| `field_validation.py` | Your own rules | `@field_validator`, `@model_validator` |
| `advanced_validators.py` | Cleaning data | Normalising email, `mode="before"`, date-range check |
| `computed_property.py` | Derived values | `@computed_field` for `total_price`, `total_amount` |

### `02_serialization/`

| File | Concept | What you learn |
|---|---|---|
| `serialization.py` | Model → dict / JSON | `model_dump()`, `model_dump_json()`, formatting dates |

📝 `pydantic.excalidraw` holds the diagrams. Open it at [excalidraw.com](https://excalidraw.com) or with the VS Code Excalidraw extension.

---

## 1️⃣ Your First Model (`first_model.py`)

```python
from pydantic import BaseModel

class User(BaseModel):
    id: int
    name: str
    is_active: bool

input_data = {"id": 1, "name": "Jeet", "is_active": True}
user1 = User(**input_data)   # ** unpacks the dict into keyword arguments
print(user1)                 # id=1 name='Jeet' is_active=True
```

- Every field is a **type hint**. Pydantic reads those hints and checks the data.
- `User(**input_data)` is the same as `User(id=1, name="Jeet", is_active=True)`.
- You get a real object, so you write `user1.name`, not `user1["name"]`.

### 🔄 Pydantic converts when it safely can

```python
User(id="1", name="Jeet", is_active="yes")
# id=1 name='Jeet' is_active=True    ← "1" became 1, "yes" became True
```

This is called **coercion** (lax mode). Data from forms, URLs and JSON often arrives as strings, so this saves a lot of manual `int(...)` calls. Something like `id="abc"` still fails, because it can't become a number.

---

## 2️⃣ Required vs Default Fields (`product_model.py`)

```python
class Product(BaseModel):
    id: int
    name: str
    price: float
    in_stock: bool = True     # has a default → optional to pass

Product(id=1, name="Laptop", price=123.2)   # ✅ in_stock is True
Product(id=3)                                # ❌ name and price are missing
```

The second line raises a `ValidationError` that lists **every** missing field at once, not only the first one:

```
2 validation errors for Product
name
  Field required [type=missing, ...]
price
  Field required [type=missing, ...]
```

| You write | Meaning |
|---|---|
| `name: str` | **Required.** Must be passed. |
| `in_stock: bool = True` | **Optional.** Uses `True` if not passed. |
| `image_url: Optional[str] = None` | **Optional, can be `None`.** |
| `name: str = Field(...)` | **Required.** The `...` (Ellipsis) means "no default". |

⚠️ `Optional[str]` alone does **not** make a field optional to pass. It only means the value is allowed to be `None`. It's the `= None` default that makes it skippable.

---

## 3️⃣ Collection Types (`field_example.py`)

```python
from typing import List, Optional, Dict

class Cart(BaseModel):
    user_id: int
    items: List[str]               # a list where every item is a str
    quantities: Dict[str, int]     # keys are str, values are int

class BlogPost(BaseModel):
    title: str
    content: str
    image_url: Optional[str] = None   # str or None, defaults to None
```

Pydantic checks **inside** the collection too:

- `quantities={"laptop": "2"}` ✅ works, because the string `"2"` is safely turned into the `int` 2.
- `items=["Laptop", 5]` ❌ fails. Pydantic v2 does **not** turn a number into a `str` for you.

💡 On Python 3.9+ you can write `list[str]` and `dict[str, int]` without importing from `typing`. On 3.10+, `str | None` means the same as `Optional[str]`.

---

## 4️⃣ Field Constraints with `Field()` (`employee_model.py`)

Type hints say *what type*. `Field()` says *what values are allowed*.

```python
from pydantic import BaseModel, Field

class Employee(BaseModel):
    name: str = Field(..., min_length=3, max_length=50,
                      description="Employee Name", examples=["Jeet Yadav"])
    salary: float = Field(..., ge=10000, le=150000)
    age: int = Field(..., ge=0, le=150)
    email: str = Field(..., pattern=r"^[\w.+-]+@[\w-]+\.[\w.]+$")
```

| Argument | Works on | Meaning |
|---|---|---|
| `...` | any | Required, no default |
| `default=` | any | Default value |
| `gt` / `ge` | numbers | Greater than / greater than or equal |
| `lt` / `le` | numbers | Less than / less than or equal |
| `min_length` / `max_length` | `str`, `list` | Length limits |
| `pattern` | `str` | Must match this regex |
| `description` | any | Documentation (shows up in FastAPI docs) |
| `examples` | any | A **list** of example values for docs |
| `alias` | any | Accept a different key name, e.g. `alias="userName"` |

🧠 **Memory trick:** `g` = greater, `l` = less, `e` = "or equal". So `ge=1` means "at least 1".

---

## 5️⃣ Nested Models (`nested_model.py`)

A field's type can be **another model**. This is called *model composition*.

```python
class Address(BaseModel):
    street: str
    city: str
    postal_code: str
    country: str

class User(BaseModel):
    id: int
    name: str
    address: Address          # a model inside a model
```

You can build it two ways, and both give the same result:

```python
# 1. Pass an Address object
User(id=1, name="Jeet", address=Address(street="...", city="Bengaluru", ...))

# 2. Pass a plain nested dict: Pydantic builds the Address for you
User(**{"id": 1, "name": "Heer",
        "address": {"street": "...", "city": "Bengaluru", ...}})
```

Option 2 is how real JSON from an API arrives, and Pydantic validates **every level**. If `postal_code` is missing deep inside, the error tells you the exact path: `address.postal_code`.

---

## 6️⃣ Deep Nesting and Unions (`advanced_nested_model.py`)

### Optional nested model

```python
class Company(BaseModel):
    name: str
    address: Optional[Address] = None    # a company may have no address

class Employee(BaseModel):
    name: str
    company: Optional[Company] = None    # an employee may have no company
```

### One list, several shapes: `Union`

```python
class TextContent(BaseModel):
    type: str = "text"
    content: str

class ImageContent(BaseModel):
    type: str = "image"
    url: str
    alt_text: str

class Article(BaseModel):
    title: str
    sections: List[Union[TextContent, ImageContent]]   # each item is either one
```

Pydantic tries each type and picks the one that fits best. For larger projects, use a `Literal` type tag (a *discriminated union*) so it knows straight away:

```python
from typing import Literal
class TextContent(BaseModel):
    type: Literal["text"]
    content: str

from typing import Annotated
Section = Annotated[Union[TextContent, ImageContent], Field(discriminator="type")]

class Article(BaseModel):
    title: str
    sections: List[Section]     # the discriminator goes on the Union, not the List
```

### Chains: City → State → Country

```python
class Country(BaseModel):  name: str; code: str
class State(BaseModel):    name: str; country: Country
class City(BaseModel):     name: str; state: State

class Organisation(BaseModel):
    name: str
    head_quarter: Address
    branches: List[Address] = []     # ⚠️ colon, not "="
```

💡 A mutable default like `= []` is **safe** in Pydantic, because it copies the default for each object. In a normal class or function default, the same list would be shared by everyone.

---

## 7️⃣ A Model That Holds Itself (`self_reference.py`)

A comment can have replies, and each reply is also a comment.

```python
class Comment(BaseModel):
    id: int
    content: str
    replies: Optional[List['Comment']] = None   # 'Comment' in quotes

Comment.model_rebuild()
```

- `'Comment'` is in **quotes** because when Python reads this line, the `Comment` class isn't finished yet. A quoted name is a *forward reference*: "I'll tell you what this is later."
- `model_rebuild()` says "the class is done now, go resolve those names". (Modern Pydantic often does this for you, but calling it is harmless and makes the intent clear.)

⚠️ **Watch the field name.** By default, Pydantic **silently ignores** keys it doesn't know. If the model says `replied` but you pass `replies=[...]`, there's no error, and your replies just disappear. To catch typos like this, forbid unknown keys:

```python
from pydantic import ConfigDict
class Comment(BaseModel):
    model_config = ConfigDict(extra="forbid")
```

---

## 8️⃣ Custom Validators (`field_validation.py`, `advanced_validators.py`)

`Field()` handles simple limits. For your **own rules**, write a validator.

### `@field_validator`: check one field

```python
from pydantic import BaseModel, field_validator

class User(BaseModel):
    username: str

    @field_validator("username")
    @classmethod
    def username_length(cls, v):
        if len(v) < 4:
            raise ValueError("Username must be at least 4 characters.")
        return v            # ⚠️ always return the value!
```

- The string names which field(s) to check. You can list several: `@field_validator("first_name", "last_name")`.
- **Raise `ValueError`** to reject. Pydantic turns it into a `ValidationError`.
- **Return the value** to accept it. Forget the `return` and the field becomes `None`.
- Add `@classmethod` under the decorator, as the Pydantic docs do.

### Transforming data, not just checking it

A validator can return a **changed** value. This is the "clean it on the way in" pattern:

```python
class User(BaseModel):
    email: str

    @field_validator("email")
    @classmethod
    def normalize_email(cls, v):
        return v.lower().strip()     # "  Jeet@MAIL.com " → "jeet@mail.com"
```

### `mode="before"` vs `mode="after"`

| Mode | Runs | You receive | Use it to |
|---|---|---|---|
| `"after"` (default) | **After** Pydantic's type check | Already the right type | Check business rules |
| `"before"` | **Before** the type check | The raw input, any type | Fix messy input first |

```python
class Product(BaseModel):
    price: float                                # the final type you want

    @field_validator("price", mode="before")
    @classmethod
    def parse_price(cls, v):
        if isinstance(v, str):
            return float(v.replace("$", ""))    # "$4.44" → 4.44
        return v
```

Without `mode="before"`, `"$4.44"` would fail the `float` check before your code ever ran.

### `@model_validator`: rules across several fields

Some rules need **two fields at once**, like "passwords must match" or "end date after start date".

```python
from pydantic import model_validator

class SignUpData(BaseModel):
    password: str
    confirm_password: str

    @model_validator(mode="after")
    def passwords_match(self):
        if self.password != self.confirm_password:
            raise ValueError("Passwords do not match.")
        return self          # ⚠️ return the model
```

With `mode="after"`, every field is already validated, and you receive the **model object** itself, so write it as a normal method with `self`.

### 🔁 Order of operations

```
raw input
   │
   ├─► model_validator(mode="before")    ← whole raw dict
   ├─► field_validator(mode="before")    ← each raw value
   ├─► Pydantic type check + Field() limits
   ├─► field_validator(mode="after")     ← each typed value
   └─► model_validator(mode="after")     ← the finished model
```

---

## 9️⃣ Computed Fields (`computed_property.py`)

Some values shouldn't be *stored*, they should be *calculated* from other fields.

```python
from pydantic import BaseModel, Field, computed_field

class Booking(BaseModel):
    user_id: int
    room_id: int
    nights: int = Field(..., ge=1)
    rate_per_night: float

    @computed_field
    @property
    def total_amount(self) -> float:
        return self.nights * self.rate_per_night

booking = Booking(user_id=123, room_id=432, nights=3, rate_per_night=100.0)
print(booking.total_amount)    # 300.0
print(booking.model_dump())
# {'user_id': 123, 'room_id': 432, 'nights': 3, 'rate_per_night': 100.0, 'total_amount': 300.0}
```

| | Plain `@property` | `@computed_field` + `@property` |
|---|---|---|
| `booking.total_amount` works | ✅ | ✅ |
| Appears in `model_dump()` / JSON | ❌ | ✅ |

- Decorator order matters: `@computed_field` goes **on top**.
- The return type hint (`-> float`) is required, so Pydantic knows how to serialise it.
- It can never get out of date, because it's recalculated every time.

---

## 🔟 Serialization: Model → dict / JSON (`02_serialization/serialization.py`)

Validation brings data **in**. Serialization sends it **out** (to an API response, a file, a database).

```python
user.model_dump()        # → Python dict
user.model_dump_json()   # → JSON string
# Without a custom serializer, a datetime stays a datetime object in model_dump()
# and becomes "2026-12-25T16:50:15" in JSON.
```

Nested models are converted too: `address` becomes a nested dict / JSON object.

### Useful options

```python
user.model_dump(include={"id", "name"})       # only these fields
user.model_dump(exclude={"email"})            # everything except these
user.model_dump(exclude_none=True)            # drop fields that are None
user.model_dump(exclude_unset=True)           # only fields that were actually passed
user.model_dump(by_alias=True)                # use alias names as keys
user.model_dump(mode="json")                  # a dict, but with JSON-safe values
user.model_dump_json(indent=2)                # pretty-printed JSON
```

### Going the other way: JSON / dict → model

```python
User.model_validate({"id": 1, ...})            # from a dict
User.model_validate_json('{"id": 1, ...}')     # straight from a JSON string
```

### Custom date format: use `@field_serializer`

Older code (and the first version of this file) uses `json_encoders` in `model_config`. It still works, but Pydantic v2 marks it **deprecated** (it prints a warning and will be removed in v3). The modern way, which `serialization.py` now uses:

```python
from pydantic import field_serializer

class User(BaseModel):
    createdAt: datetime

    @field_serializer("createdAt")
    def format_created_at(self, v: datetime) -> str:
        return v.strftime("%d-%m-%Y %H:%M:%S")
```

Unlike `json_encoders`, this also applies to `model_dump()`, not just to JSON.

---

## 🗺️ Cheat Sheet

```python
from pydantic import (BaseModel, Field, ConfigDict, ValidationError,
                      field_validator, model_validator,
                      computed_field, field_serializer)

class Model(BaseModel):
    model_config = ConfigDict(extra="forbid")   # reject unknown keys

    a: int                                     # required
    b: str = "x"                               # default
    c: Optional[str] = None                    # may be None, may be skipped
    d: int = Field(..., ge=0, le=100)          # required, with limits
    e: List[str] = []                          # safe mutable default

m = Model(**data)              # create from a dict
Model.model_validate(data)     # same, explicit
Model.model_validate_json(s)   # from a JSON string
m.model_dump()                 # → dict
m.model_dump_json()            # → JSON string
m.model_copy(update={"a": 2})  # copy with changes

try:
    Model(**bad_data)
except ValidationError as e:
    print(e.errors())          # list of every problem, as dicts
```

---

## 🔁 Pydantic v1 → v2 Names

Many tutorials and Stack Overflow answers still use v1. If you see these, use the v2 name:

| v1 (old) | v2 (use this) |
|---|---|
| `.dict()` | `.model_dump()` |
| `.json()` | `.model_dump_json()` |
| `.parse_obj()` | `.model_validate()` |
| `.parse_raw()` | `.model_validate_json()` |
| `.copy()` | `.model_copy()` |
| `@validator` | `@field_validator` |
| `@root_validator` | `@model_validator` |
| `class Config:` | `model_config = ConfigDict(...)` |
| `Field(regex=...)` | `Field(pattern=...)` |
| `json_encoders` | `@field_serializer` |
| `update_forward_refs()` | `model_rebuild()` |

---

## ⚠️ Common Mistakes

Every one of these was a real bug in this folder at some point (now fixed). The **Where** column says which file it was in, so you can compare.

| Mistake | Where it was | Fix |
|---|---|---|
| `from pydantic import BaseMode` | `employee_model.py` | It's `BaseModel` |
| `field_validtor` | `advanced_validators.py` | Spell it `field_validator`. The import fails otherwise. |
| `Field(regex=r"")` | `employee_model.py` | v2 renamed it to `pattern=`. `regex=` raises an error. An empty pattern also checks nothing. |
| `examples="Jeet Yadav"` | `employee_model.py` | `examples` must be a **list**: `examples=["Jeet Yadav"]` |
| `branches=List[Address] = []` | `advanced_nested_model.py` | Use a colon: `branches: List[Address] = []` |
| `addess`, `all_text` | `advanced_nested_model.py` | Typos for `address`, `alt_text`. Typos in field names become part of your API! |
| Model says `replied`, data says `replies` | `self_reference.py` | Names must match. Pydantic silently drops unknown keys, so the replies vanish. |
| `v.replace('$')` | `advanced_validators.py` | `replace` needs two arguments: `v.replace("$", "")` |
| `price: str` with a parse-to-float validator | `advanced_validators.py` | Make it `price: float`, so the converted value is kept as a number. |
| Forgetting `return v` in a validator | anywhere | The field silently becomes `None`. |
| `Address` defined twice in one file | `advanced_nested_model.py` | The second definition replaces the first. Give them different names. |
| `Optional[str]` with no default | anywhere | Still **required**. Add `= None` to make it skippable. |
| Running with the wrong Python | terminal / VS Code | Pydantic must be installed in the interpreter you run. Check with `which python`. |

---

## ▶️ Running the Code

```bash
cd /path/to/Python
source .venv/bin/activate        # or: source 17_pydantic/venv/bin/activate
pip install pydantic

python 17_pydantic/01_basics/first_model.py
python 17_pydantic/02_serialization/serialization.py
```

Check you're using the right environment:

```bash
python -c "import pydantic; print(pydantic.VERSION)"
```

---

## 🎯 Key Takeaways

1. A Pydantic **model** is a class that describes the shape of your data using type hints.
2. Pydantic **validates and converts** data at the door, so the rest of your code can trust it.
3. A `ValidationError` lists **every** problem at once, with the exact path to each one.
4. `Field()` adds limits (`ge`, `max_length`, `pattern`), and `...` means required.
5. Models nest freely, and Pydantic validates every level, even from a plain nested dict.
6. `@field_validator` checks one field, `@model_validator` checks across fields. Always `return` the value.
7. `mode="before"` cleans raw input, `mode="after"` checks typed values.
8. `@computed_field` gives derived values that also show up in `model_dump()`.
9. `model_dump()` / `model_dump_json()` send data out, `model_validate()` / `model_validate_json()` bring it in.
10. Use **v2 names**. If a tutorial says `.dict()` or `@validator`, it's v1.

---

> ☕ *A good cashier checks the order slip once, so the chai wala never has to worry about it again. That's Pydantic.*
