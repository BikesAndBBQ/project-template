# FastAPI Review Topics

Items to review and discuss while learning FastAPI.

## 1. Decorators - How They Work Under the Hood

**Question:** How do decorators actually work in Python? What's happening when we write `@router.get("/path")`?

**Why this matters:** FastAPI uses decorators extensively, and understanding them will help debug issues and write better code.

**To explore:**
- Function wrapping mechanics
- How decorators can take arguments (`@router.get("/path")` vs `@property`)
- How FastAPI's decorators register routes
- Writing our own simple decorator

---

## 2. Enums - Why Inherit from Both str and Enum?

**Question:** In the FastAPI tutorial, enum classes inherit from both `str` and `Enum`. Why?

```python
class ModelName(str, Enum):
    alexnet = "alexnet"
    resnet = "resnet"
    lenet = "lenet"
```

**Sub-questions:**
- Why inherit from both `str` and `Enum`?
- Is this actually a dict, or is it a class with class variables?
- Why do the keys match the values? (`alexnet = "alexnet"`)
- What's the difference between `ModelName.alexnet` and `"alexnet"`?

**Related:** Multiple inheritance in general - how does Python handle this?

---

## 3. Documentation and Security in Production

**Question:** How should we handle auto-generated API docs (`/docs`, `/redoc`) in production?

**Sub-questions:**
- Should docs be disabled in production?
  - Public APIs: probably keep them?
  - Private/internal APIs: probably hide them?
- How do we turn off docs endpoints?
- **Validation errors:** The API returns detailed validation errors. Is there a security risk here?
  - Do detailed errors leak information about our API structure?
  - Should we sanitize error messages in production?
  - What's the trade-off between helpful errors and security?

**To research:**
- FastAPI settings for disabling docs
- Best practices for error messages in production
- What information is safe to expose in errors

---

## 4. Boolean Query Parameters - True Value Conventions

**Question:** FastAPI docs say boolean query parameters can be set to true with: `1`, `true`, `on`, `yes` (case insensitive). Where does this come from?

**Sub-questions:**
- Is this FastAPI's decision?
- Is this HTTP/URL query string convention?
- Is this coming from Python itself?
- What about false values - are there similar alternatives?

**Example:**
```
/items?active=1      # true
/items?active=true   # true
/items?active=True   # true
/items?active=on     # true
/items?active=yes    # true
```

---

## 5. Pydantic: dict() vs model_dump()

**Question:** What's the difference between `dict()` and `model_dump()` in Pydantic?

**Sub-questions:**
- When should you use each?
- Is `dict()` deprecated?
- Are there performance differences?
- What about `model_dump_json()`?

---

## 6. How FastAPI Knows a Parameter is the Request Body

**Question:** How does FastAPI know a parameter should be parsed from the JSON body?

```python
@router.post("/items")
async def create_item(item: Item):  # How does it know this is the body?
    return item
```

**Sub-questions:**
- Is it because the parameter type is a Pydantic class?
- Is it because the HTTP method is POST?
- Or some other mechanism?
- **What if you have multiple Pydantic parameters?** Is that an error?
  ```python
  @router.post("/items")
  async def create_item(item: Item, other: OtherModel):  # Error?
      return item
  ```

---

## 7. Accessing Pydantic Model Fields

**Question:** Do you need to use `item.dict()` or `item.model_dump()` to access fields of a Pydantic object?

```python
@router.post("/items")
async def create_item(item: Item):
    # Can you do: item.name ?
    # Or do you need: item.dict()["name"] ?
    # Or: item.model_dump()["name"] ?
    return item
```

**Sub-questions:**
- When can you access fields directly (`.name`)?
- When do you need to convert to dict first?
- What's the actual type of the `item` parameter?

---

## 8. When to Use .items() vs Direct List/Dict Access

**Question:** When do I need to use `.items()` on a dictionary vs using it directly as a list or dict?

**Context from tutorial:**
```python
# When can I do this?
for item in some_dict:
    ...

# vs when do I need this?
for key, value in some_dict.items():
    ...

# And what about lists - when are they iterable directly?
```

**Sub-questions:**
- What does `.items()` actually return?
- When iterating a dict without `.items()`, what do you get? (keys? values? pairs?)
- Are there similar methods like `.keys()` and `.values()`?
- How does this relate to FastAPI's handling of response data?

---

## 9. Pydantic Class Field Syntax - Type Annotations Without Assignment

**Question:** What are the `var_name: str` lines in Pydantic classes semantically?

```python
class Item(BaseModel):
    name: str          # What is this exactly?
    price: float
    is_offer: bool | None = None  # This one has a default

# vs traditional Python classes:
class RegularClass:
    name = "default"   # Assignment
    count = 0          # Assignment
```

**Sub-questions:**
- Are these just type hints with no assignment?
- How does this differ from regular Python class attributes?
- Why doesn't the basic Python tutorial show this pattern?
- Is this a Pydantic-specific thing, or a Python feature Pydantic uses?
- What happens under the hood when Pydantic sees these?
- Why can some have `= None` and others don't?

**Comparison:**
```python
# Regular Python class
class Person:
    name = "Unknown"  # Class attribute, all instances share

# Pydantic class
class Person(BaseModel):
    name: str  # Instance attribute declaration, each instance has its own
```

---

## 10. Path vs Query Annotations - Why Different When FastAPI Already Knows?

**Question:** FastAPI can already infer whether a parameter is from the path, query string, or body based on the route and type. Why have separate `Path()` and `Query()` annotations?

```python
from fastapi import Path, Query

@router.get("/items/{item_id}")
async def read_item(
    item_id: int = Path(...),      # FastAPI already knows this is path param
    q: str = Query(None)            # FastAPI already knows this is query param
):
    return {"item_id": item_id, "q": q}

# vs simpler:
@router.get("/items/{item_id}")
async def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "q": q}
```

**Sub-questions:**
- Do `Path()` and `Query()` have different features/options?
- What can you do with `Path()` that you can't with `Query()` and vice versa?
- When do you need to use them vs when can you skip them?
- Is it just for validation (min_length, max_length, ge, le, etc.)?
- Does using them provide better OpenAPI documentation?
- Why not a single `Param()` annotation with the location inferred?

**Key insight:** You can use a Pydantic model with `Query()` annotation to define a group of query parameters!
```python
class FilterParams(BaseModel):
    skip: int = 0
    limit: int = 10
    search: str | None = None

@router.get("/items")
async def read_items(filters: FilterParams = Query()):
    # filters.skip, filters.limit, filters.search
    # Becomes: /items?skip=0&limit=10&search=foo
```

**Related questions:**
- How does `Query()` tell FastAPI that this Pydantic model should be query params instead of request body?
- **Can you mix multiple Pydantic models for query parameters?**
  ```python
  class PaginationParams(BaseModel):
      skip: int = 0
      limit: int = 10

  class FilterParams(BaseModel):
      search: str | None = None
      model_config = {"extra": "forbid"}

  @router.get("/items")
  async def read_items(
      pagination: PaginationParams = Query(),
      filters: FilterParams = Query()
  ):
      # Does this work?
      # Or does extra="forbid" in FilterParams conflict with pagination params?
  ```
- **Can you mix Pydantic models with individual query params?**
  ```python
  @router.get("/items")
  async def read_items(
      pagination: PaginationParams = Query(),
      category: str = Query(None),  # Individual param
      active: bool = True
  ):
      # Does this work? Or must ALL query params be in the model?
  ```
- How does `extra="forbid"` interact with other parameters in the function signature?
- Use case: Reusable pagination model mixed with endpoint-specific filters

---

## Additional Topics to Add

(Add more as you continue reading the FastAPI tutorial)
