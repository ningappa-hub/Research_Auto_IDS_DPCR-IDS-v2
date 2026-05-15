# DPCR-IDS Fix Execution Checklist - Quick Reference

**Purpose:** Quick reference for which issues to work on and in what order  
**Last Updated:** May 14, 2026  
**Track Progress:** Update this file as you complete each fix

---

## 🎯 START HERE: Next 3 Actions

```
IMMEDIATE (Today):
□ Issue #12: Config validation (1 hour)
  └─ File: src/dpcr_ids/config.py
  └─ Test: Add test_config_detects_typo_keys()
  └─ Mark COMPLETED in CHANGELIST.md

□ Issue #2: CAN features configurable (1 hour)  
  └─ File: src/dpcr_ids/data/can.py
  └─ Test: Add test_can_feature_count_mismatch_detection()
  └─ Mark COMPLETED in CHANGELIST.md

□ Issue #1: Remove Ethernet dropout (30 min)
  └─ File: src/dpcr_ids/models/eth_student.py
  └─ Test: Add test_eth_student_dropout_not_duplicated()
  └─ Mark COMPLETED in CHANGELIST.md
```

---

## 📊 Priority Matrix

### CRITICAL - MUST FIX FIRST (Affects Research Validity)
```
Priority 1 (Fix Today):
[_] Issue #12 - Config validation (FOUNDATION - prerequisite)
[_] Issue #2  - CAN features configurable (FOUNDATION - prerequisite)
[_] Issue #1  - Ethernet dropout fix (MODEL - affects predictions)
[_] Issue #3  - ONNX shapes from config (MODEL - breaks simulation)
[_] Issue #8  - Calibration in ONNX (MODEL - affects simulation)

Priority 2 (This Week):
[_] Issue #5  - Model state dict validation
[_] Issue #6  - Ethernet teacher documentation
[_] Issue #7  - Fusion allocation tests
[_] Issue #4  - Ethernet validation
[_] Issue #9  - Distillation teacher check

Priority 3 (Next Week):
[_] Issue #11 - Expert override documentation
[_] Issue #10 - Fallback training handling
[_] Issue #13 - Temperature scaling bounds
[_] Issue #17 - Data existence validation
[_] Issue #14 - Normalization versioning
[_] Issue #15 - Logit edge cases
[_] Issue #16 - ONNX batch consistency
[_] Issue #18 - Type hints (optional)
[_] Issue #19 - Unused imports (optional)
[_] Issue #20 - Config tests (optional)
```

---

## ⚙️ How Issues Depend on Each Other

```
START FOUNDATION LAYER:
├─ #12 (Config validation) ─┬─→ #2 (CAN features)
│                           ├─→ #4 (Ethernet validation)
│                           └─→ #5 (Model loading)
│
├─ #14 (Normalization)
├─ #17 (Data exists check)
└─ #4 (Frame/label validation)
  
THEN MODEL LAYER:
├─ #1 (Dropout) ─┬─→ #8 (Calibration export) ─→ #13 (Temp bounds)
│               └─→ #9 (Distillation teacher)
│
├─ #3 (ONNX shapes) [depends on #12, #2]
├─ #5 (State dict) [depends on #12]
└─ #6 (Teacher docs)

THEN INTEGRATION:
├─ #7 (Fusion tests)
├─ #11 (Expert override)
├─ #10 (Fallback training)
└─ #16 (ONNX batch)

FINALLY CODE QUALITY:
├─ #18 (Type hints)
├─ #19 (Unused imports)
└─ #20 (Config tests)
```

---

## 🔄 Daily Progress Template

**Use this format in CHANGELIST.md:**

```markdown
## [DATE] - Daily Progress

### Completed Today:
- [x] Issue #12: Config validation ✓
- [x] Issue #2: CAN features ✓

### In Progress:
- [ ] Issue #1: Dropout fix (40% complete)

### Tests Added:
- test_config_detects_typo_keys ✓ PASSED
- test_can_feature_count_mismatch ✓ PASSED

### Blockers:
- None

### Tomorrow:
- Continue Issue #1
- Start Issue #3
- Run full test suite
```

---

## ✅ Phase Completion Checklist

### Phase 1: Foundation (Days 1-3)
**Status:** Not Started  
**Issues:** #12, #2, #14, #4, #17  

```
□ Issue #12 COMPLETED - Config validation
□ Issue #2 COMPLETED - CAN features configurable
□ Issue #14 COMPLETED - Normalization versioning  
□ Issue #4 COMPLETED - Ethernet validation
□ Issue #17 COMPLETED - Data exists check
□ All foundation tests PASS
□ CHANGELIST.md updated
□ Run: pytest tests/test_config.py tests/test_can_data.py -v
```

### Phase 2: Model Pipeline (Days 4-7)
**Status:** Not Started  
**Issues:** #1, #3, #5, #6, #8, #9, #13, #15  

```
□ Issue #1 COMPLETED - Dropout fix
□ Issue #5 COMPLETED - State dict validation
□ Issue #3 COMPLETED - ONNX shapes
□ Issue #8 COMPLETED - Calibration export
□ Issue #13 COMPLETED - Temperature bounds
□ Issue #15 COMPLETED - Logit edge cases
□ Issue #9 COMPLETED - Distillation teacher
□ Issue #6 COMPLETED - Teacher documentation
□ All model tests PASS
□ CHANGELIST.md updated
□ Run: pytest tests/test_training_pipeline.py -v
```

### Phase 3: Integration & Testing (Days 8-10)
**Status:** Not Started  
**Issues:** #7, #10, #11, #16  

```
□ Issue #7 COMPLETED - Fusion tests
□ Issue #11 COMPLETED - Expert override docs
□ Issue #10 COMPLETED - Fallback handling
□ Issue #16 COMPLETED - ONNX batch
□ All integration tests PASS
□ CHANGELIST.md updated
□ Run: pytest tests/ -v
```

### Phase 4: Verification (Days 11-14)
**Status:** Not Started  

```
□ README.md updated
□ REPRODUCE.md updated
□ INTEGRATION_GUIDE.md created
□ End-to-end test PASSES
□ All 20 issues COMPLETED in CHANGELIST.md
□ Code review completed
```

---

## 🧪 Test Command Reference

**After each fix, run:**
```bash
# Quick test (specific issue)
pytest tests/test_config.py::test_config_detects_typo_keys -v

# Module test
pytest tests/test_training_pipeline.py -v

# Full test suite
pytest tests/ -v

# Coverage report
pytest tests/ --cov=src/dpcr_ids --cov-report=html
```

---

## 📋 Files to Update as You Go

1. **CHANGELIST.md** - Update every time you complete an issue
2. **EXECUTION_CHECKLIST.md** (this file) - Update daily progress
3. **FIX_STRATEGY.md** - Reference, don't update
4. **Code files** - Make the actual fixes
5. **Test files** - Add tests for each fix

---

## 🚨 DO NOT Do These Things

```
❌ Do NOT work on issue #3 before #12 and #2
❌ Do NOT skip tests - every fix needs a test
❌ Do NOT update CHANGELIST.md only at the end
❌ Do NOT work on multiple issues simultaneously
❌ Do NOT commit without updating CHANGELIST.md
❌ Do NOT change unrelated code
```

---

## ✨ When You're Stuck

```
"I don't know what to fix next"
→ Look at FIX_STRATEGY.md PHASE X section

"Which file do I edit?"
→ Look at CHANGELIST.md under [ISSUE#X] - File:

"What tests do I add?"
→ Look at CHANGELIST.md under [ISSUE#X] - Tests to Add:

"Is this issue complete?"
→ Mark it COMPLETED in CHANGELIST.md only after tests PASS

"Should I fix issue X before issue Y?"
→ Check the dependency graph above
```

---

## 📈 Success Metrics

```
✓ All 20 issues COMPLETED in CHANGELIST.md
✓ Test coverage > 85% for fixed code
✓ All pytest tests PASS
✓ No hardcoded values remaining
✓ All config values loaded from YAML
✓ ONNX models include metadata
✓ Documentation updated
→ PROJECT IS READY FOR RESEARCH PUBLICATION
```

---

## 🎉 Final Validation

When you think you're done:

```bash
# Run all tests
pytest tests/ -v --tb=short

# Check coverage
pytest tests/ --cov=src/dpcr_ids --cov-report=term-missing

# Verify CHANGELIST.md is complete
# (all 20 issues should say COMPLETED with dates)

# Try end-to-end pipeline
python -m dpcr_ids prepare-data configs/research_pipeline.yaml
python -m dpcr_ids train-student configs/research_pipeline.yaml can
python -m dpcr_ids train-student configs/research_pipeline.yaml ethernet
python -m dpcr_ids train-teacher-eth configs/research_pipeline.yaml
python -m dpcr_ids train-fusion configs/research_pipeline.yaml
python -m dpcr_ids train-distilled-student configs/research_pipeline.yaml can
python -m dpcr_ids train-distilled-student configs/research_pipeline.yaml ethernet
python -m dpcr_ids export-onnx configs/research_pipeline.yaml can
python -m dpcr_ids export-onnx configs/research_pipeline.yaml ethernet
```

If all passes → **All fixes are complete!** 🎊

---

**Last updated:** 2026-05-14  
**Next review:** After each phase completion
