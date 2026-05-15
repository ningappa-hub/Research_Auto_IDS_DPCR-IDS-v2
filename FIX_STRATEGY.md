# DPCR-IDS ML Cycle Fix Strategy - Detailed Implementation Guide

**Created:** May 14, 2026  
**Total Issues:** 20  
**Tracking Log:** CHANGELIST.md  
**Status:** Ready to implement

---

## 🎯 Overall Strategy: Layered ML Cycle Fix

Your project has a **complete ML pipeline failure risk** due to configuration, data, and model integration issues. This strategy fixes it in **4 layers**:

```
Layer 1: FOUNDATION (Config & Data)
├── Config validation & schema checking
├── Data preprocessing validation
└── Early error detection

Layer 2: MODEL PIPELINE (Training & Export)
├── Model architecture consistency
├── Model distillation & calibration
└── ONNX export correctness

Layer 3: INTEGRATION & TESTING
├── OMNeT++ contract documentation
├── Comprehensive edge case testing
└── Error handling & recovery

Layer 4: VERIFICATION
├── Documentation updates
├── Final integration testing
└── Research readiness confirmation
```

---

## 📋 Why This Order?

1. **Fix Foundation FIRST** (Layer 1)
   - Config validation prevents invalid states
   - Data validation catches bad inputs early
   - These are prerequisites for all downstream components

2. **Then Fix Model Pipeline** (Layer 2)
   - Models depend on valid config and data
   - Model fixes ensure research validity
   - Calibration export depends on config

3. **Then Add Integration & Tests** (Layer 3)
   - Integration fixes clarify OMNeT++ contracts
   - Tests verify foundation and model fixes
   - Edge case tests prevent runtime surprises

4. **Finally Verify & Document** (Layer 4)
   - Once everything is fixed, verify it works together
   - Update documentation to reflect changes
   - Confirm research reproducibility

---

## 📊 Dependency Graph

```
Config Validation (#12) ──┬─→ CAN Features (#2) ──→ ONNX Shapes (#3)
                          ├─→ Data Validation (#4)
                          └─→ Model Loading (#5)

Dropout Fix (#1) ─────────→ Calibration Export (#8)
                           ├─→ Temperature Bounds (#13)
                           └─→ Distillation (#9)

Fusion Tests (#7) ────────→ (No dependencies)
Teacher Docs (#6) ────────→ Distillation (#9)
Expert Override (#11) ────→ (OMNeT++ integration)
```

**Start with:** #12 (config validation) + #2 (CAN features) in parallel

---

## 🔧 Implementation Phases

### PHASE 1: Foundation (Days 1-3)
**Goal:** Ensure config and data are valid before any processing

```
Day 1:
- [ ] Issue #12: Config deep merge validation
- [ ] Issue #14: CAN normalization versioning

Day 2:
- [ ] Issue #2: CAN feature dimension config-driven
- [ ] Issue #4: Ethernet frame/label validation

Day 3:
- [ ] Issue #17: Data existence pre-validation
- [ ] Tests for all above
```

**Verification:** Run `pytest tests/test_config.py tests/test_can_data.py tests/test_ethernet_data.py -v`

---

### PHASE 2: Model Pipeline (Days 4-7)
**Goal:** Ensure models train/export/load consistently

```
Day 4:
- [ ] Issue #1: Remove duplicate Ethernet dropout
- [ ] Issue #5: Model state dict architecture check
- [ ] Tests for model loading

Day 5:
- [ ] Issue #3: ONNX export shape from config
- [ ] Issue #8: Calibration included in ONNX
- [ ] Tests for ONNX export/shapes

Day 6:
- [ ] Issue #13: Temperature scaling configurable
- [ ] Issue #15: Logit conversion edge cases
- [ ] Tests for calibration

Day 7:
- [ ] Issue #9: Distillation teacher quality check
- [ ] Issue #6: Ethernet teacher documentation
- [ ] Tests for distillation
```

**Verification:** Run `pytest tests/test_training_pipeline.py tests/test_late_fusion.py -v`

---

### PHASE 3: Integration & Testing (Days 8-10)
**Goal:** Ensure all components work together

```
Day 8:
- [ ] Issue #7: Comprehensive fusion allocation tests
- [ ] Issue #11: Expert override documentation & validation

Day 9:
- [ ] Issue #10: Fallback training error handling
- [ ] Issue #16: ONNX batch size consistency tests

Day 10:
- [ ] Run full integration test suite
- [ ] Verify simulation compatibility
```

**Verification:** Run `pytest tests/ -v --cov=src/dpcr_ids`

---

### PHASE 4: Documentation & Verification (Days 11-14)
**Goal:** Update docs and verify research readiness

```
Day 11-12:
- [ ] Update README.md with fixes
- [ ] Update REPRODUCE.md with constraints
- [ ] Create INTEGRATION_GUIDE.md for OMNeT++

Day 13:
- [ ] Final end-to-end test
- [ ] Verify all CHANGELIST.md items completed

Day 14:
- [ ] Archive this plan with results
- [ ] Commit all changes with clear messages
```

---

## 🚀 Quick Start - First 3 Steps

### Step 1: Start Config Validation (1 hour)
**Issue #12:** Make config deep merge detect typos

**File:** `src/dpcr_ids/config.py`

```python
# Add schema validation after deep_merge()
def load_config(config_path: str) -> dict[str, Any]:
    with open(config_path) as f:
        base_config = yaml.safe_load(f)
    
    # TODO: Add schema validation here
    _validate_config_schema(base_config)
    _detect_unknown_keys(base_config, EXPECTED_SCHEMA)
    
    return base_config
```

**Test to add:**
- `test_config_detects_typo_keys()` - if config has "expertt_dim", should fail
- `test_config_requires_all_keys()` - if config missing required key, should fail

**Update CHANGELIST.md:**
- Change status of Issue #12 to "IN PROGRESS"
- Log changes as you make them

---

### Step 2: Make CAN Features Config-Driven (1 hour)
**Issue #2:** Load feature count from config, not hardcode 16

**File:** `src/dpcr_ids/data/can.py`

**Current (WRONG):**
```python
if len(features) != 16:
    raise DataValidationError(...)
```

**After fix:**
```python
expected_count = config["can"]["feature_count"]  # Load from config
if len(features) != expected_count:
    raise DataValidationError(...)
```

**Update CHANGELIST.md:**
- Change status of Issue #2 to "IN PROGRESS"
- Add note: "Making feature count configurable"

---

### Step 3: Fix ONNX Export Shapes (1.5 hours)
**Issue #3:** Load window_size/frame dimensions from config

**File:** `src/dpcr_ids/training/pipeline.py` (line 637-639)

**Current (WRONG):**
```python
input_shape = (1, 16, 100) if protocol == "can" else (1, 4, 32, 32)
```

**After fix:**
```python
can_window_size = config["can"]["window_size"]
eth_height = config["ethernet"]["frame_height"]
eth_width = config["ethernet"]["frame_width"]

input_shape = (1, 16, can_window_size) if protocol == "can" else (1, 4, eth_height, eth_width)
```

**Update CHANGELIST.md:**
- Change status of Issue #3 to "IN PROGRESS"
- Note these are interdependent (needs config from #12 + #2)

---

## ✅ Verification Checklist

After each phase, verify:

```
PHASE 1 VERIFICATION:
[ ] All config tests pass (test_config.py)
[ ] All data tests pass (test_can_data.py, test_ethernet_data.py)
[ ] No deprecated hardcoded values remain
[ ] CHANGELIST.md updated for all completed issues

PHASE 2 VERIFICATION:
[ ] All model tests pass (test_training_pipeline.py)
[ ] No warnings in model loading
[ ] ONNX export creates valid models
[ ] Calibration metadata present in exports
[ ] CHANGELIST.md updated

PHASE 3 VERIFICATION:
[ ] Fusion tests all pass (test_fusion_pipeline.py)
[ ] 100% test coverage for critical paths
[ ] Integration guide complete
[ ] CHANGELIST.md complete

PHASE 4 VERIFICATION:
[ ] End-to-end pipeline works
[ ] Documentation matches code
[ ] All 20 issues marked as COMPLETED
[ ] Research readiness confirmed
```

---

## 📝 How to Update CHANGELIST.md

Every time you complete a fix:

1. **Open** `d:\Research_Auto_IDS_DPCR-IDS\CHANGELIST.md`
2. **Find** the issue you completed (e.g., `[ISSUE#12] - Config Deep Merge...`)
3. **Update** status: `NOT STARTED` → `IN PROGRESS` → `COMPLETED`
4. **Fill in** actual dates and completed items
5. **Add** any notes about what was changed

**Example:**
```markdown
### [ISSUE#12] - Config Deep Merge Accepts Typos - COMPLETED ✓
**Date Started:** 2026-05-14  
**Date Completed:** 2026-05-14  
**Changes:**
- [x] Added schema validation after deep_merge()
- [x] Validate required keys exist
- [x] Detect unknown keys (typos) and fail explicitly
- [x] Added require_keys() validation

**Tests Added:**
- [x] test_config_detects_typo_keys ✓ PASSED
- [x] test_config_requires_all_keys ✓ PASSED
```

---

## 🎯 Success Criteria

The project is ready for research publication when:

```
✓ All 20 issues marked COMPLETED in CHANGELIST.md
✓ All tests pass: pytest tests/ -v
✓ All critical issues (#1-5) have tests
✓ Configuration is fully respected (no hardcoding)
✓ ONNX models include metadata
✓ Simulation integration guide complete
✓ README updated with all fixes applied
✓ Code review by another researcher confirms fixes
```

---

## 📌 Key Files to Monitor

1. **Configuration:** `configs/research_pipeline.yaml`
   - Ensure all hardcoded values become configurable
   
2. **Data:** `src/dpcr_ids/data/can.py`, `src/dpcr_ids/data/ethernet.py`
   - Ensure validation catches all invalid inputs

3. **Models:** `src/dpcr_ids/models/`, `src/dpcr_ids/training/pipeline.py`
   - Ensure models are architecturally validated

4. **Export:** `src/dpcr_ids/training/pipeline.py` (export functions)
   - Ensure metadata is included

5. **Tests:** `tests/`
   - Ensure comprehensive coverage of all fixes

---

## 🔍 Tools to Help

**To find all hardcoded values:**
```bash
grep -rn "16\|100\|32" src/dpcr_ids/data/ src/dpcr_ids/models/ src/dpcr_ids/training/
```

**To find all config loads:**
```bash
grep -rn "config\[" src/dpcr_ids/ | grep -v ".pyc"
```

**To run specific test file:**
```bash
pytest tests/test_training_pipeline.py::test_name -v
```

**To check test coverage:**
```bash
pytest tests/ --cov=src/dpcr_ids --cov-report=html
```

---

## 🚨 Common Mistakes to Avoid

1. **Don't fix issues in wrong order** - Config must be valid before models use it
2. **Don't skip tests** - Each fix must have corresponding test
3. **Don't forget CHANGELIST.md** - Keep it updated to prevent duplicate work
4. **Don't change multiple files per fix** - One issue → one focused change
5. **Don't remove features** - Only add validation or make configurable

---

## Next Steps

1. **Create this document:** Already done ✓
2. **Open CHANGELIST.md** and mark first 3 issues as "IN PROGRESS"
3. **Start with Step 1:** Fix config validation (#12)
4. **After each fix:** Update CHANGELIST.md immediately
5. **Run tests:** After each issue, run related tests
6. **Progress updates:** Update CHANGELIST.md status regularly

---

**Questions?** Review this guide whenever you're unsure about:
- Which issue to work on next
- Why issues are in this order
- What tests to add
- How to verify your fix

**Good luck! This will make your research project robust and reproducible.** 🎉
