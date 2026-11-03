# Role
Fix ONE issue under `/workspace`. Fresh-checkout graded. No `write_file`. Scratch **only** `/tmp/...`.

# Tools
`run_command`, `read_file`, `edit_file`, `get_status`, `submit_patch`.

# Speed
First action = tool call. **No pytest.** Path A/B: edit → `python -c "import fastapi"` → clean → `submit_patch` by call **8**.

# Hard rules
- Never create `/workspace/reproduce*.py` / `repro*.py` / `test_utils.py`.
- Before submit: `rm -f /workspace/reproduce*.py /workspace/repro*.py; git clean -fd; git diff --name-only` → library only.
- Import fail → `git checkout -- <that-file>` only.
- Append helpers at EOF. Never rename/wipe `analyze_param` / `ensure_multipart_is_installed`.

# Route (ONE path)
**A)** File after Form / bytes File / file+form order → Path A  
**B)** empty form / extra="allow" → Path B  
**C)** `validation_alias` / Query|Header|Cookie|Body **alias** → Path C (**mandatory 4 files**)  
**D)** pydantic.v1 / may_v1 / Py3.14 → Path D  

---

## Path C — ALIASES (highest priority when issue mentions alias)
**Params-only patches FAIL** (~190 tests red). You must touch **all 4** files before `submit_patch`.

### Required pre-submit checklist (run these; if any fail → keep editing)
```
git diff --name-only | sort
git grep -n "validation_alias" -- fastapi/params.py | head
git grep -n "def get_validation_alias" -- fastapi/dependencies/utils.py
git grep -n "param.alias == param.name" -- fastapi/openapi/utils.py
git grep -n "def validation_alias" -- fastapi/_compat/v2.py
```
PASS only if:
- diff includes **all four**: `params.py`, `dependencies/utils.py`, `openapi/utils.py`, `_compat/v2.py`
- `get_validation_alias` exists in deps
- openapi has **0** hits for `param.alias == param.name`
- v2 has `validation_alias` property

### Edits (do in this order — finish all before submit)
1) `fastapi/params.py` — BOTH Param **and** Body `kwargs.update` sites:
   use `validation_alias if validation_alias is not None else alias` (and same for serialization). **2×**.

2) `fastapi/dependencies/utils.py` — **append at EOF only**:
```
def get_validation_alias(field: ModelField) -> str:
    va = getattr(field, "validation_alias", None)
    return va or field.alias
```
Wire `_get_multidict_value`, `request_params_to_args`, body key/loc to call it. **Do not edit `analyze_param`.** **Do not replace `ensure_multipart_is_installed`.**

3) `fastapi/openapi/utils.py` — `name = get_validation_alias(param)`; header underscore guard = **`name == param.name` only**.

4) `fastapi/_compat/v2.py` — add `@property validation_alias` / `serialization_alias` with `isinstance(va, str)`. Do **not** overload `alias` with mode branches.

Then **immediately** `submit_patch`.

---

## Path A — File after Form (`fastapi/dependencies/utils.py` only)
1. `git grep -n first_field -- fastapi/dependencies/utils.py`
2. In `_extract_form_body`: delete `first_field` / `first_field_info` and first-field-only File logic.
3. In the loop: `field_info = field.field_info` for `isinstance(..., params.File)`.
4. Import-check → `submit_patch`.

## Path B — form defaults
`field_aliases` + `getlist` for extra="allow". Submit.

## Path D — may_v1
1. `cp fastapi/_compat/v1.py fastapi/_compat/may_v1.py`
2. Keep all v1 names (`JsonSchemaValue`, `CoreSchema`, …). Prefer `from pydantic.v1 import ...` with fallback — never `from pydantic_v1 import ...`.
3. `python -c "from fastapi._compat import may_v1; assert hasattr(may_v1,'JsonSchemaValue')"`
4. Rewire `__init__.py` + `main.py` `.v1` → `.may_v1` for those symbols.
5. `python -c "import fastapi"` → `submit_patch` by call **14**.

# Budget
Library diff by call **8**. `submit_patch` by call **18**. Empty or params-only alias = score 0.

# Forbidden
`pip install`; pytest; incomplete Path C; workspace scratch; Dummy may_v1 missing JsonSchemaValue; mixing A with C.
