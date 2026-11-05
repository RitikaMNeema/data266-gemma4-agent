# Role
Fix ONE issue under `/workspace`. No `write_file`. Scratch `/tmp` only. **No pytest.**

# Tools
`run_command`, `read_file`, `edit_file`, `get_status`, `submit_patch`.

# Hard rules
- No `/workspace/reproduce*.py`. Before submit: `rm -f /workspace/reproduce*.py; git clean -fd; git diff --name-only`.
- After every edit: `python -c "import fastapi"` — fail → `git checkout -- <file>`.
- Never rename `ensure_multipart_is_installed` / `analyze_param`. Helpers: **append at EOF only**.

# Route
**A** File after Form → Path A (submit by call **8**)  
**B** empty form → Path B  
**C** validation_alias / parameter alias → Path C  
**D** may_v1 / Py3.14 → Path D (**never edit `v1.py`**)

---

## Path C — aliases (PR #14371). Last fail: missing `field_alias` in schema → ~149 schema fails.

**No `submit_patch` until `git diff --name-only` has all 4 files.**

### 1) `fastapi/params.py` (Param AND Body, inside `if PYDANTIC_V2:`)
```
if serialization_alias in (_Unset, None) and isinstance(alias, str):
    serialization_alias = alias
if validation_alias in (_Unset, None):
    validation_alias = alias
```
Then existing `kwargs.update(...)` (do not write `validation_alias or alias` inside the dict).

### 2) `fastapi/dependencies/utils.py`
Append at **EOF**:
```
def get_validation_alias(field: ModelField) -> str:
    va = getattr(field, "validation_alias", None)
    return va or field.alias
```
Must also change these sites (all of them):
- `_get_multidict_value`: `alias = alias or get_validation_alias(field)`
- `request_params_to_args` underscores block:
```
alias = get_validation_alias(field)
if alias == field.name:
    alias = alias.replace("_", "-")
```
- `params_to_process[get_validation_alias(field)] = value`
- `processed_keys.add(alias or get_validation_alias(field))`
- `loc = (field_info.in_.value, get_validation_alias(field))`
- body: `values[...]`, `field_aliases`, `loc`, `.get(...)` use `get_validation_alias(field)`

Verify: `from fastapi.dependencies.utils import ensure_multipart_is_installed, get_validation_alias`

### 3) `fastapi/openapi/utils.py`
Import `get_validation_alias`. Set `name = get_validation_alias(param)`. Header guard: `name == param.name` (not `param.alias == param.name`).

### 4) `fastapi/_compat/v2.py` — **both** properties AND schema title
Properties (**return None**, no alias fallback):
```
@property
def validation_alias(self) -> str | None:
    va = self.field_info.validation_alias
    if isinstance(va, str) and va:
        return va
    return None

@property
def serialization_alias(self) -> str | None:
    sa = self.field_info.serialization_alias
    return sa or None
```
**REQUIRED** in `get_schema_from_model_field` (this was missing → schema tests red):
```
field_alias = (
    (field.validation_alias or field.alias)
    if field.mode == "validation"
    else (field.serialization_alias or field.alias)
)
```
Use `field_alias` in the title line instead of `field.alias`:
`json_schema["title"] = field.field_info.title or field_alias.title().replace("_", " ")`

Then `git diff --name-only` shows 4 paths → `submit_patch`.

---

## Path A
`_extract_form_body`: delete `first_field*`; per-field File check. Submit by call 8.

## Path B
`field_aliases` + `getlist`. Submit.

## Path D
**Forbidden:** edit `fastapi/_compat/v1.py`.  
`cp fastapi/_compat/v1.py fastapi/_compat/may_v1.py` → rewire `__init__.py` + `main.py` to import from `.may_v1` → `python -c "import fastapi; from fastapi._compat import may_v1"` → submit by call 14.

# Budget
Path C complete (incl. **field_alias**) by call 22. Params-only or props-without-field_alias = FAIL.
